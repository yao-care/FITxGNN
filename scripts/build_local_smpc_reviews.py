#!/usr/bin/env python3
"""藥物頁的「在地仿單（SmPC）」區塊 —— FITxGNN 薄殼（2026-12-25 建）。

共用程式在母 repo `.claude/local_smpc_lib.py`，adapter 在 `.claude/local_smpc_ema.py`，
兩份都由 .claude/sync_site_tools.py 同步到 `tools/txgnn/.claude/`；本檔只給一份設定
（adapter 名、語言、段落的在地字樣、從許可證快照取哪個欄位當鍵、頁面文字），
不重複實作抓取、切段、節錄、gate。做法與理由同 NlTxGNN 試點（2026-12-25）。

為什麼取 4.1（Käyttöaiheet）：頁面上原本沒有任何地方寫「這個藥在這裡核准治什麼」
（快速總覽的原適應症格是許可證快照的品項數句子，沒有適應症文字）；而 5.1 講的是藥效學／作用機轉，
跟頁面既有的作用機轉區塊（取自美國 FDA 仿單）重複。核准適應症各國不同，是最不會跨站重複的一段文字。
**不翻譯**：原文本來就是芬蘭文（本站語言），所以 2026-11-19 的「當地語言摘要＋英文原文」與
auto_translate、譯文 gate 一律不跑，也不相依 claude CLI。

鍵：`snapshots/fi_licenses.json.gz` 的 own（EMA product number「EMEA/H/C/000252」）
  → EMA medicines report 完全比對。對不到就列待查，不做名稱比對（母 CLAUDE.md「讀不到資料就停」）。

用法：
  python3 scripts/build_local_smpc_reviews.py --cache <目錄> [--dry-run] [--out x.json] [藥 ...]
  python3 scripts/build_local_smpc_reviews.py --list     # 只列公開頁有沒有區塊（不連網）
  python3 scripts/build_local_smpc_reviews.py --check    # gate 用（不連網）
  python3 scripts/build_local_smpc_reviews.py --cache <目錄> --verify   # 對原始 PDF 重新切段複查
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools" / "txgnn" / ".claude"))
import local_smpc_lib as L  # noqa: E402
import local_smpc_ema as EMA  # noqa: E402,F401  （import 就會把 `ema` adapter 註冊進共用程式）

DOCS = ROOT / "docs"

CFG = {
    "site": "FITxGNN",
    "label": "在地仿單（SmPC）區塊",
    "adapter": "ema",
    "lang": "fi",
    "prefix": "fi-lsmpc",
    "key_name": "EMA-tuotenumero",
    "heading": "## Hyväksytyt käyttöaiheet (EMA, suomenkielinen valmisteyhteenveto)",
    # 插入位置：細胞毒性／安全性段之前（頁面標題有多種寫法，逐一列出）
    "before": [r"^## Sytotoksisuus\b", r"^## Turvallisuus\S*\b", r"^## Johtopäätös\b",
               r"^<!-- review:begin log -->", r"^## Tarkistusloki\b", r"^## Vastuuvapauslauseke\b"],
    "section": "4.1 Käyttöaiheet",
    # 2026-12-25：多數 EPAR 寫「Käyttöaiheet」，少數寫單數「Käyttöaihe」（Nerlynx、Erivedge），兩種都認
    "head_re": re.compile(r"^[ \t\x0c]*4[.,]?1[.)]?[ \t]*\n?\s*Käyttöaihe(?:et)?[ \t]*:?[ \t]*$", re.M),
    "next_re": re.compile(r"^[ \t\x0c]*4[.,]?2[.)]?(?:[ \t]|\n)", re.M),
    "excerpt_opts": {"min_len": 60, "max_sent": 4, "max_len": 700, "hard_max": 1100,
                     "max_lines": 8, "min_total": 8},
    "junk_re": re.compile(r"^(?:Sivu\s*\d|EMA/|EMEA/|Lääkevalmisteen nimi\b)", re.I),
    "indication_words": re.compile(
        r"hoitoon|hoidossa|hoitamiseen|hoitoa|käyttöaihe|indisoitu|indikoitu|tarkoitettu|käytetään|"
        r"ehkäisyyn|estoon|profylaksi|oireiden|lievittämiseen|korvaushoito|rokot|diagnos|anestesi|"
        r"aikuisille|aikuisten|lapsille|potilaille|potilaiden", re.I),
    # 原條件（上面）不動，另加一組：4.1 有時只是一串病名，沒有任何適應症動詞；
    # 那種只要不是別的段落的內容（annostus／vasta-aiheet／varoitukset）就收。
    "not_indication": re.compile(r"^\s*(?:Annostus|Vasta-aiheet|Yliherkkyys|Varoitukset|"
                                 r"Suositeltu annos|Antotapa)", re.I),
    "snapshot": ROOT / "snapshots" / "fi_licenses.json.gz",
    "snapshot_key": "own",
    "drugs_dir": DOCS / "_drugs",
    "reviews_file": DOCS / "_data" / "drug_reviews.json",
    "uncertain_file": DOCS / "_data" / "drug_reviews_uncertain.json",
    "sections_file": ROOT / "config" / "local_smpc_sections.json",
    "uncertain_source": "local smpc",
    "uncertain_issue": "Tälle sivulle ei löytynyt suomenkielistä valmisteyhteenvedon kohtaa 4.1",
    # 文件語言檢查（EMA 的同一份 EPAR 有 25 個語言版；路徑前綴不符時會送出英文版）
    "doc_lang_re": re.compile(r"VALMISTEYHTEENVETO|Käyttöaiheet|Annostus ja antotapa"),
    # 找不到來源時寫進待查清單的原因（共用程式的預設值是試點站的荷蘭文，這裡改成本站語言）
    "why_wrong_lang": "ei suomenkielinen asiakirja (EMA palautti toisen kielen version)",
    "why_no_section": "ei kohtaa {section}",
    "why_unusable": "(kohdassa {section} ei käyttökelpoista tekstiä)",
    "why_no_key": "tälle lääkkeelle ei ole {key}-numeroa tiedostossa {snap}",
    "max_candidates": 4,
    "via": "EMA, medicines report (xlsx) + EPAR-valmisteyhteenveto (PDF)",
    "lead": ("Seuraava teksti on lainattu sanatarkasti {product}-valmisteen suomenkielisen "
             "valmisteyhteenvedon kohdasta {section} (EMA-tuotenumero {licence_id}), sellaisena kuin "
             "{regulator} on sen julkaissut. Kyse on tämän lääkkeen itsensä hyväksytystä käyttöaiheesta "
             "— ei tällä sivulla esitetystä ennusteesta. Muilla samaa vaikuttavaa ainetta sisältävillä "
             "valmisteilla voi olla eri hyväksytty käyttöaihe."),
    "tail": ("Lähde: [{title}]({url}), kohta {section}; EMA-tuotenumero {licence_id}; "
             "valmistetiedot päivitetty {doc_date}; haettu {accessed}."),
    "source_title": "{product} — valmisteyhteenveto ({regulator})",
    "summary": "{product}-valmisteen suomenkielisen valmisteyhteenvedon kohta {section} lisätty lainauksena",
    "finding": ("頁面原本沒有芬蘭文核准適應症的原文（快速總覽只有許可證品項數，沒有適應症文字）。"
                "核准適應症是藥品本身的事實、不是模型預測，依 EMA 的芬蘭文 EPAR valmisteyhteenveto 4.1 原文節錄補上一個區塊，"
                "附可點的出處、EMA 產品編號、更新日與取用日期。模型預測、證據等級與其他正文不動。"),
    "note": ("Hyväksyttyä käyttöaihetta ei ollut tähän raporttiin koottuissa tiedoissa; "
             "tämä kohta lainaa suomenkielisen valmisteyhteenvedon kohtaa {section} ({regulator})."),
    "method": "scripts/build_local_smpc_reviews.py（2026-12-25 建；共用程式 tools/txgnn/.claude/local_smpc_lib.py、local_smpc_ema.py）",
    "reason_no_candidate": ("tämän lääkkeen {n} EMA-tuotenumerolla ei löydy myyntiluvallista, yhden "
                            "vaikuttavan aineen valmistetta (yhdistelmävalmisteita ei käytetä)"),
    "reason_no_section": "löytyneissä suomenkielisissä valmisteyhteenvedoissa ei ole käyttökelpoista kohtaa {section}",
}


def gate_errors():
    """gate（scripts/check_seo_docs.py）用：共用四項＋本 adapter 的語言檢查（第五項）。"""
    return L.gate_errors(CFG) + EMA.lang_gate_errors(CFG)


if __name__ == "__main__":
    # --check 走本檔的 gate_errors（共用四項＋語言那一項）；共用程式的 main 只跑共用四項，
    # 兩邊要一樣，不然命令列看起來過了、check_seo_docs.py 卻擋。
    if "--check" in sys.argv[1:]:
        _errs = gate_errors()
        for _e in _errs:
            print("  -", _e)
        print(f"{CFG['label']}守門：{'✗ ' + str(len(_errs)) + ' 項' if _errs else '✓'}")
        sys.exit(1 if _errs else 0)
    sys.exit(L.main(CFG))
