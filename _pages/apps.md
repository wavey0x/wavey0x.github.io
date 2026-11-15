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

<ul class="apps-list">
{%- for app in site.data.apps %}
  {%- assign domain = app.url | remove: 'https://' | remove: 'http://' | remove: 'www.' | split: '/' | first %}
  <li class="app-row">
    <span class="app-icon">
      {%- if app.logo %}
      <img src="{{ '/assets/img/' | append: app.logo | relative_url }}" alt="" width="36" height="36" loading="lazy">
      {%- endif %}
    </span>
    <div class="app-body">
      <h2 class="app-title"><a class="app-link" href="{{ app.url }}" target="_blank" rel="noopener">{{ app.title }}</a></h2>
      <p class="app-desc">{{ app.description }}</p>
    </div>
    <span class="app-domain">{{ domain }}</span>
    {%- if app.github %}
    <a class="app-source" href="{{ app.github }}" target="_blank" rel="noopener" title="Source on GitHub" aria-label="{{ app.title }} source on GitHub"><i class="fa-brands fa-github"></i></a>
    {%- endif %}
  </li>
{%- endfor %}
</ul>

</div>

<style>
.apps-header {
  text-align: center;
  padding: 0.125rem 0 1.5rem 0;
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

.apps-list {
  margin: 0;
  padding: 0;
  list-style: none;
}

/* One row per app: the whole row opens the app, the GitHub icon opens the source */
.app-row {
  position: relative;
  display: grid;
  grid-template-columns: 36px minmax(0, 1fr) auto auto;
  grid-template-areas: "icon body domain source";
  align-items: center;
  column-gap: 1.1rem;
  padding: 1.1rem 0;
  border-bottom: 1px solid var(--global-divider-color);
}

.app-row:first-child {
  border-top: 1px solid var(--global-divider-color);
}

.app-icon {
  grid-area: icon;
  position: relative;
  width: 36px;
  height: 36px;
  border-radius: 8px;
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

.app-body {
  grid-area: body;
}

.app-title {
  margin: 0;
  font-size: 1rem;
  font-weight: 600;
  line-height: 1.4;
  letter-spacing: -0.02em;
}

.app-link,
.app-link:hover {
  color: var(--global-text-color);
  text-decoration: none;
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
  outline-offset: 2px;
  border-radius: 6px;
}

.app-desc {
  margin: 0.2rem 0 0 0;
  max-width: 34rem;
  font-size: 0.875rem;
  line-height: 1.5;
  color: var(--global-text-color-muted);
}

.app-domain {
  grid-area: domain;
  font-family: var(--global-font-mono);
  font-size: 0.75rem;
  color: var(--global-text-color-muted);
  white-space: nowrap;
  transition: color 0.15s ease;
}

.app-source {
  grid-area: source;
  position: relative;
  z-index: 1;
  display: inline-flex;
  padding: 0.35rem;
  margin-right: -0.35rem;
  border-radius: 6px;
  font-size: 1rem;
  color: var(--global-text-color-muted);
  transition: color 0.15s ease;
}

.app-row:hover .app-link {
  color: var(--global-theme-color);
}

.app-row:hover .app-domain {
  color: var(--global-text-color);
}

.app-source:hover,
.app-source:focus-visible {
  color: var(--global-theme-color);
  text-decoration: none;
}

.app-source:focus-visible {
  outline: 2px solid var(--global-theme-color);
  outline-offset: 1px;
}

@media (max-width: 575.98px) {
  .apps-header h1 {
    font-size: 2rem;
  }

  .app-row {
    grid-template-columns: 32px minmax(0, 1fr) auto;
    grid-template-areas:
      "icon body source"
      ".    domain .";
    align-items: start;
    column-gap: 0.9rem;
  }

  .app-icon {
    width: 32px;
    height: 32px;
    margin-top: 0.15rem;
  }

  .app-domain {
    margin-top: 0.35rem;
  }
}
</style>
