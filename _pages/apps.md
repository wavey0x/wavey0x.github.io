---
layout: default
title: apps
permalink: /apps/
nav: true
nav_order: 1
---

<div class="post">

<div class="apps-header">
  <h1>apps</h1>
  <p>some apps i've built for exploring evm and protocol data</p>
</div>

{%- comment -%} Groups render in this order; each app's `category` in _data/apps.yml picks its group {%- endcomment -%}
{%- assign groups = "tools,dashboards" | split: "," %}
{%- for group in groups %}
<section class="apps-group" aria-labelledby="apps-{{ group }}">
  <h2 class="apps-group-heading" id="apps-{{ group }}">{{ group }}</h2>
  <ul class="apps-grid">
    {%- for app in site.data.apps %}
    {%- if app.category == group %}
    {%- assign domain = app.url | remove: 'https://' | remove: 'http://' | remove: 'www.' | split: '/' | first %}
    <li class="app">
      <span class="app-icon">
        {%- if app.logo %}
        <img src="{{ '/assets/img/' | append: app.logo | relative_url }}" alt="" width="44" height="44" loading="lazy">
        {%- endif %}
      </span>
      <div class="app-body">
        <h3 class="app-title"><a class="app-link" href="{{ app.url }}" target="_blank" rel="noopener">{{ app.title }}</a></h3>
        <p class="app-desc">{{ app.description }}</p>
        <p class="app-meta">
          <span class="app-domain">{{ domain }}</span>
          {%- if app.github %}
          <a class="app-source" href="{{ app.github }}" target="_blank" rel="noopener" aria-label="{{ app.title }} source on GitHub">source</a>
          {%- endif %}
        </p>
      </div>
    </li>
    {%- endif %}
    {%- endfor %}
  </ul>
</section>
{%- endfor %}

</div>

<style>
.apps-header {
  text-align: center;
  padding: 0.125rem 0 1.25rem 0;
}

.apps-header h1 {
  font-size: 2.25rem;
  font-weight: 500;
  color: var(--global-text-color);
  margin: 0.5rem 0 0.5rem 0;
  letter-spacing: -0.03em;
}

.apps-header p {
  font-family: var(--global-font-mono);
  font-size: 0.85rem;
  color: var(--global-text-color-muted);
  max-width: 460px;
  margin: 0 auto;
  line-height: 1.5;
  text-wrap: balance;
}

.apps-group {
  margin-top: 2rem;
}

.apps-group-heading {
  margin: 0 0 0.6rem;
  font-size: 0.75rem;
  font-weight: 500;
  letter-spacing: 0;
  color: var(--global-text-color-muted);
}

/* Two columns of equal cells divided by hairlines */
.apps-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  margin: 0;
  padding: 0;
  list-style: none;
  border-top: 1px solid var(--global-divider-color);
}

/* The whole cell opens the app; "source" sits above that link and opens GitHub */
.app {
  position: relative;
  display: grid;
  grid-template-columns: 44px minmax(0, 1fr);
  column-gap: 1rem;
  padding: 1.25rem 1.5rem 1.25rem 0;
  border-bottom: 1px solid var(--global-divider-color);
}

@media (min-width: 576px) {
  /* Pair from the end so an odd-sized group leads with one full-width app. */
  .app:first-child:nth-last-child(odd) {
    grid-column: 1 / -1;
    padding-right: 0;
  }

  .app:nth-last-child(odd):not(:first-child) {
    padding-left: 1.5rem;
    padding-right: 0;
    border-left: 1px solid var(--global-divider-color);
  }
}

.app-icon {
  position: relative;
  width: 44px;
  height: 44px;
  border-radius: 10px;
  overflow: hidden;
  background: var(--global-divider-color);
}

.app-icon img {
  display: block;
  width: 100%;
  height: 100%;
  max-width: none;
  object-fit: cover;
}

/* hairline frame so light and dark logos sit on the page the same way */
.app-icon::after {
  content: "";
  position: absolute;
  inset: 0;
  border-radius: inherit;
  box-shadow: inset 0 0 0 1px rgba(128, 128, 128, 0.25);
}

.app-title {
  margin: 0.1rem 0 0;
  font-size: 1rem;
  font-weight: 600;
  line-height: 1.4;
  letter-spacing: -0.02em;
}

.app-link,
.app-link:hover {
  color: var(--global-text-color);
  text-decoration: none;
  transition: color 0.15s ease;
}

.app-link::after {
  content: "";
  position: absolute;
  inset: 0;
}

.app-link:focus-visible {
  outline: none;
}

.app-link:focus-visible::after {
  outline: 2px solid var(--global-theme-color);
  outline-offset: -2px;
  border-radius: 4px;
}

.app:hover .app-link {
  color: var(--global-theme-color);
}

.app-desc {
  margin: 0.3rem 0 0;
  font-size: 0.875rem;
  line-height: 1.5;
  color: var(--global-text-color-muted);
}

.app-meta {
  display: flex;
  flex-wrap: wrap;
  gap: 0.25rem 1rem;
  margin: 0.6rem 0 0;
  font-family: var(--global-font-mono);
  font-size: 0.75rem;
}

.app-domain {
  color: var(--global-text-color-muted);
}

.app-source {
  position: relative;
  z-index: 1;
  color: var(--global-text-color-muted);
}

.app-source:hover,
.app-source:focus-visible {
  color: var(--global-theme-color);
  text-decoration: underline;
  text-underline-offset: 3px;
}

@media (max-width: 575.98px) {
  .apps-header h1 {
    font-size: 2rem;
  }

  .apps-grid {
    grid-template-columns: 1fr;
  }

  .app {
    padding: 1.1rem 0;
  }
}
</style>
