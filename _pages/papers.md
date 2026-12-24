---
layout: page
permalink: /papers/
title: Accepted Papers
description: Accepted papers from all three SPIGM tracks at ICLR 2027.
nav: false
nav_order: 5
---

{% if site.data.papers.size > 0 %}

<ul>
{% for paper in site.data.papers %}
  <li><strong>{{ paper.id }}</strong>. <a href="{{ paper.forum }}" target="_blank" rel="noopener noreferrer">{{ paper.title }}</a></li>
{% endfor %}
</ul>
{% else %}
We’ll announce accepted papers by **{{ site.data.workshop.notification }}**. In the meantime, [explore the three submission tracks]({{ '/#submissions' | relative_url }}).
{% endif %}
