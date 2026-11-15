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

<div class="apps-grid">
{% for app in site.data.apps %}
  <a href="{{ app.url }}" class="app-card" target="_blank" rel="noopener">
    <div class="app-icon">
      {% if app.logo %}
        <img src="{{ '/assets/img/' | append: app.logo | relative_url }}" alt="{{ app.title }}">
      {% else %}
        <i class="fas fa-cube"></i>
      {% endif %}
    </div>
    <div class="app-info">
      <h3>{{ app.title }}</h3>
      <p>{{ app.description }}</p>
    </div>
    <div class="app-links">
      <span class="app-link-visit">
        Visit <i class="fas fa-arrow-right"></i>
      </span>
      <span class="app-link-github" role="button" tabindex="0" aria-label="View {{ app.title }} on GitHub" onclick="event.preventDefault(); event.stopPropagation(); window.open('{{ app.github }}', '_blank');" onkeydown="if(event.key==='Enter'||event.key===' '){event.preventDefault(); event.stopPropagation(); window.open('{{ app.github }}', '_blank');}">
        <i class="fab fa-github"></i>
      </span>
    </div>
  </a>
{% endfor %}
</div>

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
  margin: 0;
  max-width: 460px;
  text-wrap: balance;
  margin: 0 auto;
  line-height: 1.5;
}

.apps-grid {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
  max-width: 480px;
  margin: 0 auto;
}

.app-card {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 1rem 1.25rem;
  border-radius: 10px;
  background: transparent;
  border: 1px solid var(--global-divider-color);
  transition: background 0.2s ease, border-color 0.2s ease, transform 0.2s ease, box-shadow 0.2s ease;
  text-decoration: none;
  color: inherit;
  cursor: pointer;
}

.app-card:hover {
  background: rgba(128, 128, 128, 0.1);
  border-color: var(--global-theme-color);
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
  text-decoration: none;
  color: inherit;
}

.app-card:focus {
  outline: 2px solid var(--global-theme-color);
  outline-offset: 2px;
}

.app-icon {
  width: 42px;
  height: 42px;
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--global-divider-color);
  border-radius: 8px;
  color: var(--global-text-color-light);
  font-size: 1.1rem;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
}

.app-icon img {
  width: 100%;
  height: 100%;
  object-fit: contain;
  border-radius: 8px;
}

.app-info {
  flex: 1;
  min-width: 0;
}

.app-info h3 {
  margin: 0 0 0.2rem 0;
  font-size: 0.95rem;
  font-weight: 600;
  color: var(--global-text-color);
  text-shadow: 0 1px 2px rgba(0, 0, 0, 0.1);
}

.app-info p {
  margin: 0;
  font-size: 0.8rem;
  color: var(--global-text-color-light);
  line-height: 1.4;
}

.app-links {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  flex-shrink: 0;
}

.app-link-visit {
  font-family: var(--global-font-mono);
  font-size: 0.75rem;
  font-weight: 500;
  color: var(--global-text-color-light);
  display: flex;
  align-items: center;
  gap: 0.3rem;
  text-decoration: none;
  padding: 0.4rem 0.75rem;
  border-radius: 5px;
  transition: color 0.15s ease, background 0.15s ease;
}

.app-link-visit:hover {
  color: var(--global-text-color);
  background: var(--global-divider-color);
  text-decoration: none;
}

.app-link-github {
  width: 32px;
  height: 32px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 6px;
  color: var(--global-text-color);
  font-size: 1rem;
  transition: background 0.15s ease;
  cursor: pointer;
}

.app-link-github:hover {
  background: var(--global-divider-color);
  text-decoration: none;
}

.app-link-github:focus {
  outline: 2px solid var(--global-theme-color);
  outline-offset: 2px;
  background: var(--global-divider-color);
}

@media (max-width: 500px) {
  .apps-header h1 {
    font-size: 2rem;
  }

  .app-card {
    padding: 0.875rem 1rem;
  }

  .app-link-visit {
    display: none;
  }
}
</style>
