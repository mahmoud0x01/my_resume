import { build } from 'esbuild';
import { load } from 'cheerio';
import { createElement } from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import { ArrowDownToLine, ArrowLeft, ArrowRight, ArrowUp, ArrowUpRight, Award, Box, BriefcaseBusiness, ChevronDown, CodeXml, Eye, FileBadge, FlaskConical, GitFork, GraduationCap, Mail, Menu, Moon, Network, Send, ShieldCheck, Sun } from 'lucide-react';
import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { cp, mkdir, readFile, readdir, rename, rm, writeFile } from 'node:fs/promises';
import { dirname, join, relative } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = dirname(fileURLToPath(import.meta.url));
const project = dirname(root);
const cache = join(root, '.cache');
const source = join(cache, 'source');
const stage = join(root, 'dist-next');
const output = join(root, 'dist');
const publicURL = new URL(process.env.PORTFOLIO_BASE_URL || 'https://mahmoudouf.com/');
if (!publicURL.pathname.endsWith('/')) publicURL.pathname += '/';
const base = publicURL.pathname;
const icons = { github: GitFork, linkedin: BriefcaseBusiness, telegram: Send, envelope: Mail, cube: Box, flask: FlaskConical, certificate: FileBadge, award: Award, 'shield-halved': ShieldCheck, shield: ShieldCheck, eye: Eye, 'user-graduate': GraduationCap, 'graduation-cap': GraduationCap, timeline: Network, 'clock-rotate-left': Network, 'file-arrow-down': ArrowDownToLine, 'arrow-left': ArrowLeft, 'angle-up': ArrowUp, 'angle-down': ChevronDown, twitter: ArrowUpRight, whatsapp: Send, 'digital-ocean': Network, pinterest: Network, dell: Network };
const mark = (Icon, size = 16, className) => renderToStaticMarkup(createElement(Icon, { size, className, strokeWidth: 1.7, 'aria-hidden': true, focusable: 'false' }));
const escaped = (value) => String(value).replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('"', '&quot;');
const theme = `<script>try{const t=localStorage.getItem('pref-theme');if(t==='dark'||(!t&&matchMedia('(prefers-color-scheme: dark)').matches))document.documentElement.dataset.theme='dark'}catch{}</script>`;

function localURL(value) {
  if (value.startsWith('/') && !value.startsWith('//')) return base === '/' || value.startsWith(base) ? value : base.slice(0, -1) + value;
  if (!/^https?:\/\//i.test(value)) return value;
  const url = new URL(value);
  if (url.origin === publicURL.origin || url.hostname === 'mahmoudouf.com') return localURL(url.pathname) + url.search + url.hash;
  return value;
}

function redesignHeader($, lang) {
  const ru = lang === 'ru';
  const home = `${base}${ru ? 'ru/' : ''}`;
  const links = $('.nav-center-links a').map((_, el) => {
    const href = $(el).attr('href');
    return `<a href="${escaped(home + href.slice(href.indexOf('#')))}">${escaped($(el).text().trim())}</a>`;
  }).get().join('');
  const locales = $('.nav-lang-switch').html() || '';
  const social = $('.nav-social-icon').map((_, el) => $.html(el)).get().join('');
  const switchLabel = ru ? 'Переключить цветовую тему' : 'Toggle color theme';
  const navLabel = ru ? 'Навигация' : 'Navigation';
  $('#profileHeader').replaceWith(`<header class="prototype-header"><a href="#main-content" class="skip-link">${ru ? 'К содержанию' : 'Skip to content'}</a>
    <div class="header-frame"><div class="header-glass-layer" data-header-glass aria-hidden="true"></div><a class="wordmark" href="${home}">${mark(CodeXml, 18)}<span>Mahmoud Ouf</span></a>
      <nav class="section-navigation" aria-label="${navLabel}"><div class="nav-motion" data-nav-links>${links}</div></nav>
      <div class="header-controls"><div class="locale-switch" role="group" aria-label="${ru ? 'Язык' : 'Language'}">${locales}</div>
      <button class="theme-button" data-theme-button type="button" aria-label="${switchLabel}" aria-pressed="false">${mark(Moon, 17, 'icon-moon')}${mark(Sun, 17, 'icon-sun')}</button></div>
      <details class="mobile-navigation"><summary aria-label="${navLabel}">${mark(Menu, 21)}${mark(ChevronDown, 14)}</summary><nav aria-label="${navLabel}">${links}</nav></details>
    </div></header>`);
  $('footer .footer-inner').replaceWith(`<div class="footer-socials">${social}</div>`);
}

async function readFeaturedCovers() {
  const covers = new Map();
  for (const home of ['index.html', 'ru/index.html']) {
    const $ = load(await readFile(join(source, home), 'utf8'));
    const links = $('.writing-card h3 a').map((_, link) => $(link).attr('href')).get();
    for (const href of links) {
      const url = new URL(href, publicURL);
      if (url.origin !== publicURL.origin || !url.pathname.startsWith(base) || covers.has(url.pathname)) continue;
      const article = await readFile(join(source, url.pathname.slice(base.length), 'index.html'), 'utf8');
      const image = load(article)('.blog-featured-image img').attr('src');
      if (image) covers.set(url.pathname, image);
    }
  }
  return covers;
}

function redesignHome($, lang, covers, archive) {
  $('#path').remove();
  const content = $('.hero-recruiter-content');
  const identity = $('.hero-identity-card');
  const portrait = identity.find('.hero-portrait');
  const eyebrow = content.find('.hero-eyebrow');
  eyebrow.before($('<div class="portrait-frame panel-axis"></div>').append(portrait));
  const stage = $('<div class="hero-stage"></div>');
  content.prepend(stage.append(content.children().not('.hero-cards-page')));
  identity.find('.identity-card-meta, .identity-card-name, .identity-card-role').remove();
  identity.find('dd br').replaceWith(' · ');
  stage.append(identity);
  const actions = $('.hero-actions');
  actions.find('.hero-action-primary').prepend(mark(ArrowDownToLine, 17));
  actions.find('.hero-action-secondary').append(mark(ArrowUpRight, 16));
  actions.find('.hero-action-primary').wrap('<div data-glare-action></div>');
  $('.hero-cards-page .card').each((_, el) => {
    const proof = $(el);
    proof.find('.label').append(proof.find('.rank-pill'));
    proof.find('.detail br').replaceWith(' ');
    proof.find('.top,.scan,.cube,.arrow,.rule').remove();
    proof.find('.inner').prepend(proof.children('.cap'));
    proof.append(mark(ArrowUpRight, 19, 'proof-arrow'));
    const count = proof.find(proof.hasClass('ctf') ? '.number b' : '.number').contents().first();
    if (count[0]?.type === 'text') {
      count.replaceWith(escaped(count[0].data).replace(/\d+(?:[.,]\d+)?/, (value) => `<span data-proof-count>${value}</span>`));
    }
  });
  $('.hero-micro-links a').append(mark(ArrowUpRight, 12));
  $('.hero-action, .hero-cards-page a').removeAttr('onclick');
  $('.disclosure-card, .cred-card, .hero-cards-page .card').attr('data-spotlight', '');
  $('.writing-card').each((_, el) => {
    const card = $(el);
    const href = card.find('h3 a').attr('href');
    const image = href && covers.get(new URL(href, publicURL).pathname);
    if (!image) return;
    card.addClass('writing-card--with-cover');
    card.append($('<div class="writing-card-content"></div>').append(card.contents()));
    const cover = $('<img alt="" loading="lazy" decoding="async">').attr('src', image);
    card.prepend($('<span class="writing-card-media"></span>').append(cover));
  });
  const writingGrid = $('.writing-featured-grid');
  const writeups = writingGrid.children('.writing-card');
  const ru = lang === 'ru';
  if (writeups.length > 1) {
    writingGrid.wrap(`<div class="writing-carousel" data-writing-carousel role="region" aria-label="${ru ? 'Избранные статьи' : 'Featured writeups'}" aria-roledescription="${ru ? 'карусель' : 'carousel'}"></div>`);
    writingGrid.attr('id', 'featured-writeups');
    const dots = writeups.map((index, el) => {
      const title = $(el).find('h3').text().trim();
      return `<button type="button" data-slide="${index}" aria-label="${escaped(title)}" aria-controls="featured-writeups"><span></span></button>`;
    }).get().join('');
    writingGrid.after(`<div class="writing-carousel-controls" hidden>
      <button type="button" data-previous aria-controls="featured-writeups" aria-label="${ru ? 'Предыдущая статья' : 'Previous writeup'}">${mark(ArrowLeft, 19)}</button>
      <div class="writing-carousel-dots">${dots}</div>
      <button type="button" data-next aria-controls="featured-writeups" aria-label="${ru ? 'Следующая статья' : 'Next writeup'}">${mark(ArrowRight, 19)}</button>
    </div><p class="blog-sr-only" data-writing-status aria-live="polite"></p>`);
  }
  const articlePath = (href) => new URL(href, publicURL).pathname.replace(/\/+$/, '');
  const pinned = new Set(writeups.find('h3 a').map((_, link) => articlePath($(link).attr('href'))).get());
  const more = new Map();
  for (const article of archive.get(ru ? 'ru' : 'en') || []) {
    const path = articlePath(article.href);
    if (!pinned.has(path)) more.set(path, article);
  }
  if (more.size) {
    const rows = [...more.values()].map(({ title, href, meta }) => `<li><a href="${escaped(href)}"><span class="writing-index-title">${escaped(title)}</span><span class="writing-index-meta">${escaped(meta)}</span>${mark(ArrowUpRight, 16)}</a></li>`).join('');
    $('#writing .writing-archive-link').before(`<section class="writing-index" aria-labelledby="writing-index-title"><h3 id="writing-index-title">${ru ? 'Другие статьи' : 'More writeups'}</h3><ul>${rows}</ul></section>`);
  }
  $('.contact-card').prepend(`<div class="contact-axis panel-axis" aria-hidden="true">${mark(Mail, 18)}</div>`);
  $('.contact-link').each((_, el) => {
    const action = $(el);
    const icon = action.children('i');
    const glass = $('<span class="contact-glass-icon" aria-hidden="true"><span class="contact-glass-back"></span><span class="contact-glass-front"></span></span>');
    glass.find('.contact-glass-front').append(icon);
    action.prepend(glass).append(mark(ArrowUpRight, 13, 'contact-link-arrow'));
  });
  $('#experience').addClass('recruiter-section');
  const experience = $('#experience > .container > h3');
  experience.replaceWith($('<div class="recruiter-section-heading"><h2 id="experience-title"></h2></div>').find('h2').text(experience.text()).end());
  $('#experience').attr('aria-labelledby', 'experience-title');
  const archiveURL = `${base}${ru ? 'ru/' : ''}blogs/`;
  $('.writing-archive-link a, .writing-count-note a').attr('href', archiveURL);
  if (ru) $('.disclosure-card--featured a[href^="/blogs/"]').attr('href', (_, href) => archiveURL + href.slice('/blogs/'.length));
}

async function readArchive() {
  const archive = new Map();
  for (const [key, folder] of [['en', 'blogs'], ['ru', 'ru/blogs']]) {
    const pages = [join(source, folder, 'index.html')];
    try {
      const numbers = (await readdir(join(source, folder, 'page'))).filter((name) => /^\d+$/.test(name)).sort((a, b) => a - b);
      for (const number of numbers) pages.push(join(source, folder, 'page', number, 'index.html'));
    } catch { /* The archive fits on one page. */ }
    const entries = [];
    for (const path of pages) {
      let html;
      try { html = await readFile(path, 'utf8'); } catch { continue; }
      const $ = load(html);
      $('.blog-card').each((_, element) => {
        const card = $(element);
        const link = card.find('.blog-card-title a');
        if (!link.attr('href')) return;
        entries.push({
          title: link.text().trim(),
          href: link.attr('href'),
          image: card.find('.blog-card-media img').attr('src'),
          meta: card.find('.blog-card-meta').text().replace(/\s+/g, ' ').trim(),
        });
      });
    }
    archive.set(key, entries);
  }
  return archive;
}

function redesignBlog($, lang, archive) {
  const ru = lang === 'ru';
  const blogRoot = `${base}${lang === 'ru' ? 'ru/' : ''}blogs/`;
  $('.blogs-back-link, .blogs-back-to-portfolio').attr('href', `${base}${lang === 'ru' ? 'ru/' : ''}`);
  $('.blog-breadcrumb .blog-back-link').attr('href', blogRoot);
  $('.blog-card-media img').attr('decoding', 'async');
  $('#blog-view-counter').prev('.blog-meta-separator').remove();
  $('#blog-view-counter').remove();
  $('.blog-card').attr('data-spotlight', '');
  if ($('#single').length) {
    const trimSlash = (path) => path.replace(/\/+$/, '');
    const layout = $('.blog-layout');
    $('.blog-breadcrumb-current, .blog-breadcrumb-separator').remove();
    const toc = $('.blog-sidebar .toc');
    if (toc.find('#TableOfContents a').length) {
      toc.find('details').removeAttr('open');
      $('.blog-article-header').after(toc.addClass('article-toc'));
    }
    const share = $('.blog-sidebar .social');
    const backLabel = $('.blog-breadcrumb .blog-back-link span').text().trim();
    const end = $('<div class="article-end"></div>');
    end.append($('.blog-article-header .blog-article-tags'));
    const cover = $('.blog-main-column .blog-featured-image');
    const coverSource = cover.find('img').attr('src');
    if (coverSource && !$('.blog-prose img').toArray().some((img) => localURL($(img).attr('src') || '') === localURL(coverSource))) {
      cover.find('img').attr('loading', 'lazy');
      end.append($('<details class="article-cover"></details>').append($('<summary></summary>').text(ru ? 'Обложка статьи' : 'Article cover'), cover));
    } else {
      cover.remove();
    }
    if (share.length) end.append($('<h2 class="blog-sidebar-heading"></h2>').text(share.find('.blog-sidebar-heading').text().trim()), share.find('.blog-share-list'));
    end.append(`<a class="article-end-back" href="${blogRoot}">${mark(ArrowLeft, 15)}<span>${escaped(backLabel)}</span></a>`);
    layout.append(end);
    const all = archive.get(ru ? 'ru' : 'en') || [];
    const here = trimSlash(new URL($('meta[property="og:url"]').attr('content') || '', publicURL).pathname);
    const at = all.findIndex((entry) => trimSlash(new URL(entry.href, publicURL).pathname) === here);
    const count = Math.min(3, all.length - (at >= 0 ? 1 : 0));
    const following = Array.from({ length: Math.max(count, 0) }, (_, step) => all[(at + 1 + step) % all.length]);
    const cards = following.map((entry) => `<article class="blog-card" data-spotlight><a class="blog-card-media" href="${escaped(entry.href)}" tabindex="-1" aria-hidden="true">${entry.image ? `<img src="${escaped(entry.image)}" alt="" loading="lazy" decoding="async">` : ''}</a><div class="blog-card-body"><p class="blog-card-meta">${escaped(entry.meta)}</p><h3 class="blog-card-title"><a href="${escaped(entry.href)}">${escaped(entry.title)}</a></h3></div></article>`).join('');
    if (cards) layout.after(`<aside class="article-next" aria-labelledby="article-next-title"><h2 id="article-next-title" class="article-next-title">${ru ? 'Читайте дальше' : 'Keep reading'}</h2><div class="blog-archive-grid">${cards}</div></aside>`);
    $('.blog-sidebar').remove();
  }
  $('[href*="/tags/"]').each((_, element) => {
    const href = $(element).attr('href');
    const tags = `${base}tags/`;
    const local = localURL(href);
    if (lang === 'ru' && local.startsWith(tags)) $(element).attr('href', `${base}ru/tags/${local.slice(tags.length)}`);
  });
}

function transform(html, covers, archive, assetVersion) {
  const $ = load(html);
  if (!$('#profileHeader').length) {
    const refresh = $('meta[http-equiv=refresh]');
    const content = refresh.attr('content');
    if (!content) return html;
    refresh.attr('content', content.replace(/(url=)(.*)$/i, (_, key, url) => key + localURL(url)));
    return $.html();
  }
  const lang = $('html').attr('lang');
  const home = Boolean($('#hero').length);
  const article = Boolean($('#single').length);
  const code = Boolean($('.term-block').length);
  const scripts = $('script').filter((_, el) => /\/terminal\.js/.test($(el).attr('src') || '')).toArray();
  $('body').attr('class', home ? 'portfolio-home' : article ? 'portfolio-article' : 'portfolio-index');
  $('script').not('[type="application/ld+json"]').remove();
  $('style, link[rel="stylesheet"], link[rel="preconnect"], link[rel="preload"][href*="fonts.googleapis"], #search-content, noscript:has(img[src*="countapi"])').remove();
  $('img').filter((_, el) => $(el).attr('src') === '/images/me-avatar.png').attr('src', '/prototype-assets/portrait.webp');
  redesignHeader($, lang);
  if (home) redesignHome($, lang, covers, archive);
  else redesignBlog($, lang, archive);
  $('i[class]').not('.blog-prose i').each((_, el) => {
    const icon = (($(el).attr('class') || '').split(/\s+/).findLast(name => name.startsWith('fa-')) || '').slice(3);
    if (icons[icon]) $(el).replaceWith(mark(icons[icon]));
    else $(el).remove();
  });
  $('#topScroll').removeAttr('onclick');
  if ($('#main-content img[alt="Page not found"]').length) $('body').addClass('portfolio-not-found');
  $('a[href], img[src], source[src], link[rel="icon"], iframe[src]').each((_, el) => {
    const attr = $(el).attr('href') === undefined ? 'src' : 'href';
    $(el).attr(attr, localURL($(el).attr(attr)));
  });
  $('head').append(`${theme}<link rel="stylesheet" href="${base}prototype-assets/main.css?v=${assetVersion}">`);
  $('body').append(`<script type="module" src="${base}prototype-assets/main.js?v=${assetVersion}"></script>`);
  if (article && code) {
    for (const script of scripts) {
      const src = escaped(localURL($(script).attr('src')));
      $('body').append(`<script defer src="${src}"></script>`);
    }
  }
  return $.html();
}

await mkdir(cache, { recursive: true });
await rm(source, { recursive: true, force: true });
execFileSync(process.env.HUGO_BIN || 'hugo', [
  '--source', project, '--destination', source, '--baseURL', publicURL.href,
  '--cacheDir', join(cache, 'hugo'), '--noBuildLock',
], { env: { ...process.env, HUGO_RESOURCEDIR: join(cache, 'hugo-resources') }, stdio: 'inherit' });
const covers = await readFeaturedCovers();
const archive = await readArchive();
await rm(stage, { recursive: true, force: true });
await cp(source, stage, { recursive: true, filter: (path) => {
  const rel = relative(source, path);
  if (/^(?:bootstrap-5|fontawesome-6|css)(?:\/|$)/.test(rel)) return false;
  return !/^js\/(?!terminal\.js$)/.test(rel);
} });
const assets = join(stage, 'prototype-assets');
await build({ absWorkingDir: root, entryPoints: ['motion/main.jsx'], bundle: true, minify: true, format: 'esm', target: ['es2022', 'safari16.4'], jsx: 'automatic', outfile: join(assets, 'main.js'), loader: { '.woff2': 'file', '.woff': 'file' }, assetNames: 'fonts/[name]-[hash]', legalComments: 'external' });
const assetVersion = createHash('sha256')
  .update(await readFile(join(assets, 'main.js')))
  .update(await readFile(join(assets, 'main.css')))
  .digest('hex').slice(0, 12);
for (const file of await readdir(stage, { recursive: true })) {
  if (!file.endsWith('.html') || file.startsWith('viewer/')) continue;
  const path = join(stage, file);
  const html = await readFile(path, 'utf8');
  const redesigned = transform(html, covers, archive, assetVersion);
  if (html !== redesigned) await writeFile(path, redesigned);
}
await cp(join(root, 'assets/portrait.webp'), join(stage, 'prototype-assets/portrait.webp'));
await cp(join(root, 'motion/React-Bits-LICENSE.md'), join(stage, 'prototype-assets/React-Bits-LICENSE.md'));
await cp(join(root, 'node_modules/liquid-glass-react/LICENSE'), join(stage, 'prototype-assets/Liquid-Glass-LICENSE.txt'));
if (publicURL.hostname !== 'mahmoudouf.com') await rm(join(stage, 'CNAME'), { force: true });
await writeFile(join(stage, '.nojekyll'), '');
await rm(output, { recursive: true, force: true });
await rename(stage, output);
console.log(`Static portfolio exported to ${output} (base ${base}).`);
