---
layout: page
permalink: /schedule/
title: Schedule
description: The tentative program includes six invited talks, six contributed talks, a panel discussion and two poster sessions. The workshop date and room will be announced here.
nav: true
nav_order: 3
---

We’ll livestream the invited talks and panel discussion. We also plan to host a virtual poster session on Gather.town. [Meet the invited speakers]({{ '/#speakers' | relative_url }}).

<table id="standings">
  <thead><tr><th scope="col">Time</th><th scope="col">Session</th></tr></thead>
  <tbody>
    <tr><th scope="row">08:30–08:40</th><td>Opening remarks</td></tr>
    <tr><th scope="row">08:40–09:10</th><td>Invited talk 1</td></tr>
    <tr><th scope="row">09:10–09:40</th><td>Invited talk 2</td></tr>
    <tr><th scope="row">09:40–10:10</th><td>Contributed talks 1–3</td></tr>
    <tr class="break"><th scope="row">10:10–10:30</th><td>Coffee break</td></tr>
    <tr><th scope="row">10:30–11:00</th><td>Invited talk 3</td></tr>
    <tr><th scope="row">11:00–11:30</th><td>Invited talk 4</td></tr>
    <tr class="break"><th scope="row">11:30–12:00</th><td>Lunch break</td></tr>
    <tr><th scope="row">12:00–13:00</th><td>Poster session 1</td></tr>
    <tr><th scope="row">13:00–14:00</th><td>
      <strong>Panel discussion</strong><br>
      <a href="{{ '/#panel' | relative_url }}">What Should Change, and What Should Stay?</a>
      <ul>{% for person in site.data.people.panelists %}<li>{{ person.name }} ({{ person.affiliation }})</li>{% endfor %}</ul>
    </td></tr>
    <tr><th scope="row">14:00–14:30</th><td>Invited talk 5</td></tr>
    <tr class="break"><th scope="row">14:30–15:00</th><td>Coffee break</td></tr>
    <tr><th scope="row">15:00–15:30</th><td>Invited talk 6</td></tr>
    <tr><th scope="row">15:30–16:00</th><td>Contributed talks 4–6</td></tr>
    <tr><th scope="row">16:00–16:30</th><td>Awards, takeaways and closing</td></tr>
    <tr><th scope="row">16:30–17:30</th><td>Poster session 2</td></tr>
    <tr><th scope="row">17:30–18:00</th><td>Informal networking</td></tr>
  </tbody>
</table>
