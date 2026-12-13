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
  <p>tools and dashboards for exploring Ethereum and DeFi</p>
</div>

{%- comment -%} Groups render in this order; each app's `category` in _data/apps.yml picks its group {%- endcomment -%}
{%- assign groups = "tools,dashboards" | split: "," %}
{%- for group in groups %}
<section class="apps-group" aria-labelledby="apps-{{ group }}">
  <h2 class="apps-group-heading" id="apps-{{ group }}">{{ group }}</h2>
  <ul class="apps-list">
    {%- for app in site.data.apps %}
    {%- if app.category == group %}
    {%- assign domain = app.url | remove: 'https://' | remove: 'http://' | remove: 'www.' | split: '/' | first %}
    <li class="app">
      <span class="app-icon">
        {%- if app.logo %}
        <img src="{{ '/assets/img/' | append: app.logo | relative_url }}" alt="" width="36" height="36" loading="lazy">
        {%- endif %}
      </span>
      <div class="app-identity">
        <h3 class="app-title"><a class="app-link" href="{{ app.url }}" target="_blank" rel="noopener">{{ app.title }}</a></h3>
        <span class="app-domain">{{ domain }}</span>
      </div>
      <p class="app-desc">{{ app.description }}</p>
      {%- if app.github %}
      <a class="app-source" href="{{ app.github }}" target="_blank" rel="noopener" aria-label="{{ app.title }} source on GitHub">source</a>
      {%- endif %}
      <svg class="app-arrow" aria-hidden="true" width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round">
        <path d="M4 12 12 4M4 4h8v8"/>
      </svg>
    </li>
    {%- endif %}
    {%- endfor %}
  </ul>
</section>
{%- endfor %}

</div>

<style>
.apps-header {
  display: flex;
  align-items: baseline;
  flex-wrap: wrap;
  gap: 0.5rem 1.125rem;
  padding-top: 0.5rem;
}

.apps-header h1 {
  font-size: 2rem;
  font-weight: 600;
  margin: 0;
  letter-spacing: -0.04em;
}

.apps-header p {
  font-family: var(--global-font-mono);
  font-size: 0.8125rem;
  color: var(--global-text-color-muted);
  margin: 0;
  text-wrap: balance;
}

.apps-group {
  margin-top: 1.75rem;
}

.apps-group-heading {
  margin: 0 0 0.6rem;
  font-size: 0.8125rem;
  font-weight: 500;
  letter-spacing: 0;
}

.apps-list {
  margin: 0;
  padding: 0;
  list-style: none;
  border-top: 1px solid var(--global-divider-color);
}

/* The whole row opens the app. The source link sits above that hit area. */
.app {
  position: relative;
  display: grid;
  grid-template-columns: 2.25rem minmax(9.625rem, 23%) 1fr 3.375rem 1rem;
  grid-template-areas: "icon identity description source arrow";
  align-items: center;
  column-gap: 0.875rem;
  padding: 0.875rem 0;
  border-bottom: 1px solid var(--global-divider-color);
}

.app:hover {
  background: color-mix(in srgb, var(--global-text-color) 3%, transparent);
}

.app-icon {
  grid-area: icon;
  position: relative;
  aspect-ratio: 1;
  border-radius: 9px;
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

.app-identity {
  grid-area: identity;
  overflow-wrap: anywhere;
}

.app-title {
  margin: 0;
  font-size: 0.9375rem;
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

.app:hover .app-link,
.app:hover .app-arrow {
  color: var(--global-theme-color);
}

.app-desc {
  grid-area: description;
  margin: 0;
  font-size: 0.875rem;
  line-height: 1.45;
  color: var(--global-text-color-muted);
  text-wrap: pretty;
}

.app-domain,
.app-source {
  display: block;
  font-family: var(--global-font-mono);
  font-size: 0.75rem;
  color: var(--global-text-color-muted);
}

.app-source {
  grid-area: source;
  justify-self: end;
  padding: 0.5rem 0;
  z-index: 1;
}

.app-source:hover,
.app-source:focus-visible {
  color: var(--global-theme-color);
  text-decoration: underline;
  text-underline-offset: 3px;
}

.app-arrow {
  grid-area: arrow;
  color: var(--global-text-color-muted);
  pointer-events: none;
}

@media (max-width: 680px) {
  .apps-header {
    flex-direction: column;
  }

  .app {
    grid-template-columns: 2rem 1fr auto 1rem;
    grid-template-areas:
      "icon identity source arrow"
      ". description description description";
    gap: 0.3125rem 0.625rem;
  }
}
</style>
