---
layout: default
title: Terveysuutiset
nav_order: 30
permalink: /news/
has_children: true
description: "Automaattisesti kootut terveysuutiset FITxGNN-sivuston lääkkeistä ja ennustetuista käyttöaiheista"
---

# Terveysuutiset

<div class="key-takeaway">
Automaattisesti kootut terveysuutiset FITxGNN-sivuston lääkkeistä ja ennustetuista käyttöaiheista. Jokainen sivu linkittää lääkeraporttiin ja näyttää, miksi uutinen liitettiin.
</div>

---

## Kaikki uutiset

{% assign items = site.news | where_exp: "n", "n.layout != 'id_redirect'" | sort: 'title' %}
{% if items.size == 0 %}
Aiheeseen liittyviä uutisia ei vielä ole.
{% else %}
{% for item in items %}- [{{ item.title }}]({{ item.url | relative_url }})
{% endfor %}
{% endif %}

---

<div class="disclaimer">
<strong>Vastuuvapauslauseke</strong><br>
Tämän sivun uutiset kerätään automaattisesti ja ne on tarkoitettu vain tutkimuskäyttöön; ne eivät ole lääketieteellistä neuvontaa.
</div>
