// Sprylo — light interaction (no framework)
(function () {
  // Mobile drawer
  const drawer = document.getElementById('drawer');
  const toggle = document.querySelector('.nav-toggle');
  const close  = document.querySelector('.drawer-close');

  function setDrawer(open) {
    if (!drawer || !toggle) return;
    drawer.classList.toggle('is-open', open);
    drawer.setAttribute('aria-hidden', String(!open));
    toggle.setAttribute('aria-expanded', String(open));
    document.body.style.overflow = open ? 'hidden' : '';
  }
  toggle && toggle.addEventListener('click', () => setDrawer(!drawer.classList.contains('is-open')));
  close  && close.addEventListener('click', () => setDrawer(false));
  drawer && drawer.querySelectorAll('a').forEach((a) => a.addEventListener('click', () => setDrawer(false)));
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && drawer && drawer.classList.contains('is-open')) setDrawer(false);
  });

  // Category tabs (just visual switch)
  document.querySelectorAll('.tabs').forEach((tablist) => {
    tablist.querySelectorAll('.tab').forEach((tab) => {
      tab.addEventListener('click', () => {
        tablist.querySelectorAll('.tab').forEach((t) => {
          t.classList.remove('is-active');
          t.setAttribute('aria-selected', 'false');
        });
        tab.classList.add('is-active');
        tab.setAttribute('aria-selected', 'true');
      });
    });
  });

  // Product gallery thumbnails
  const thumbs = document.querySelectorAll('.gallery-thumbs button');
  const mainImg = document.querySelector('.gallery-main img');
  thumbs.forEach((t) => {
    t.addEventListener('click', () => {
      thumbs.forEach((x) => x.classList.remove('is-active'));
      t.classList.add('is-active');
      const src = t.querySelector('img')?.src;
      if (src && mainImg) mainImg.src = src.replace(/w=\d+/, 'w=900');
    });
  });

  // Helpers
  const formatMoney = (val) =>
    '$' + Number(val || 0).toLocaleString('en-US', {
      minimumFractionDigits: 2,
      maximumFractionDigits: 2,
    });

  const slugify = (str) =>
    String(str || 'item')
      .toLowerCase()
      .replace(/[^a-z0-9]+/g, '-')
      .replace(/^-|-$/g, '') || 'item';

  // ==========================================
  // CART STATE (starts EMPTY: [])
  // ==========================================
  const CART_KEY = 'sprylo_cart_v1';
  const TAX_RATE = 0.08;
  let promoDiscount = 0;

  function getCart() {
    try {
      const raw = localStorage.getItem(CART_KEY);
      if (raw === null) {
        localStorage.setItem(CART_KEY, JSON.stringify([]));
        return [];
      }
      const parsed = JSON.parse(raw);
      return Array.isArray(parsed) ? parsed : [];
    } catch (_) {
      return [];
    }
  }

  function saveCart(items) {
    try {
      localStorage.setItem(CART_KEY, JSON.stringify(items));
    } catch (_) {}
    updateCartBadge();
    renderCartPage();
  }

  function addToCart(product) {
    if (!product || !product.name) return;
    const id = product.id || slugify(product.name);
    const price = Number(product.price) || 0;
    const cart = getCart();
    const existing = cart.find((x) => x.id === id);

    if (existing) {
      existing.qty = (parseInt(existing.qty, 10) || 1) + 1;
    } else {
      cart.push({
        id,
        name: product.name.trim(),
        price,
        img: product.img || '',
        url: product.url || '/wishlist/',
        qty: 1,
      });
    }
    saveCart(cart);
  }

  function updateCartBadge() {
    const totalQty = getCart().reduce((sum, item) => sum + (parseInt(item.qty, 10) || 1), 0);
    const headerCartCount = document.querySelector('.icon-btn--cart .count');
    if (headerCartCount) headerCartCount.textContent = String(totalQty);
  }

  const cartList = document.querySelector('.cart-list');

  function renderCartPage() {
    if (!cartList) return;
    const items = getCart();

    if (!items.length) {
      cartList.innerHTML = `
        <div style="padding:36px 20px; text-align:center; border:1px solid var(--rule); border-radius:14px; background:var(--bg);">
          <h3 style="margin-bottom:8px;">Your cart is empty</h3>
          <p style="color:var(--fg-mute); margin-bottom:16px;">Add products from the store or wishlist to see them here.</p>
          <a href="/wishlist/" class="btn btn--indigo">Go to wishlist →</a>
        </div>
      `;
    } else {
      cartList.innerHTML = items.map((item) => {
        const qty = Math.max(1, parseInt(item.qty, 10) || 1);
        const rowTotal = (Number(item.price) || 0) * qty;
        return `
          <div class="cart-row" data-cart-id="${item.id}" data-unit-price="${Number(item.price || 0).toFixed(2)}">
            <img src="${item.img}" alt="${item.name.replace(/"/g, '&quot;')}" />
            <div>
              <a href="${item.url}" class="name">${item.name}</a>
              <div class="meta">Unit price: ${formatMoney(item.price)}</div>
            </div>
            <div class="qty">
              <button type="button" data-act="-" aria-label="Decrease quantity">−</button>
              <input type="text" value="${qty}" aria-label="Quantity" />
              <button type="button" data-act="+" aria-label="Increase quantity">+</button>
            </div>
            <div class="subtotal">${formatMoney(rowTotal)}</div>
            <button type="button" class="remove" aria-label="Remove item">✕</button>
          </div>
        `;
      }).join('');
    }

    recalculateCart();
  }

  function recalculateCart() {
    const items = getCart();
    const subtotal = items.reduce(
      (sum, item) => sum + (Number(item.price) || 0) * Math.max(1, parseInt(item.qty, 10) || 1),
      0
    );
    const totalItems = items.reduce(
      (sum, item) => sum + Math.max(1, parseInt(item.qty, 10) || 1),
      0
    );

    const discount = subtotal > 0 ? Math.min(promoDiscount, subtotal) : 0;
    const tax = subtotal * TAX_RATE;
    const total = Math.max(0, subtotal + tax - discount);

    const lines = document.querySelectorAll('.cart-summary .cart-line:not(.is-total)');
    if (lines[0]) {
      lines[0].firstElementChild.textContent = `Subtotal · ${totalItems} ${totalItems === 1 ? 'item' : 'items'}`;
      lines[0].lastElementChild.textContent = formatMoney(subtotal);
    }
    if (lines[2]) lines[2].lastElementChild.textContent = formatMoney(tax);
    if (lines[3]) lines[3].lastElementChild.textContent = discount > 0 ? `−${formatMoney(discount)}` : formatMoney(0);

    const totalEl = document.querySelector('.cart-summary .cart-line.is-total span:last-child');
    if (totalEl) totalEl.textContent = formatMoney(total);

    updateCartBadge();
  }

  if (cartList) {
    cartList.addEventListener('click', (e) => {
      const row = e.target.closest('.cart-row');
      if (!row) return;
      const id = row.getAttribute('data-cart-id');
      const items = getCart();
      const idx = items.findIndex((x) => x.id === id);
      if (idx < 0) return;

      if (e.target.closest('.remove')) {
        items.splice(idx, 1);
        saveCart(items);
        return;
      }

      if (e.target.closest('[data-act="-"]')) {
        items[idx].qty = Math.max(1, (parseInt(items[idx].qty, 10) || 1) - 1);
        saveCart(items);
        return;
      }

      if (e.target.closest('[data-act="+"]')) {
        items[idx].qty = (parseInt(items[idx].qty, 10) || 1) + 1;
        saveCart(items);
      }
    });

    cartList.addEventListener('change', (e) => {
      const input = e.target.closest('.qty input');
      if (!input) return;
      const row = input.closest('.cart-row');
      const id = row?.getAttribute('data-cart-id');
      const items = getCart();
      const idx = items.findIndex((x) => x.id === id);
      if (idx < 0) return;
      items[idx].qty = Math.max(1, parseInt(input.value, 10) || 1);
      saveCart(items);
    });
  }

  const promoBox = document.querySelector('.promo-input');
  if (promoBox) {
    const promoInput = promoBox.querySelector('input');
    const promoBtn = promoBox.querySelector('button');
    promoBtn && promoBtn.addEventListener('click', () => {
      const code = (promoInput?.value || '').trim().toUpperCase();
      if (code === 'WELCOME20') promoDiscount = 56;
      else if (code === 'SPRYLO10') promoDiscount = 30;
      else if (!code) promoDiscount = 0;
      else promoDiscount = 20;
      recalculateCart();
    });
  }

  // Color swatches & option pills (visual switch)
  document.querySelectorAll('.color-swatches, .option-pills').forEach((group) => {
    group.querySelectorAll('button').forEach((b) => {
      b.addEventListener('click', () => {
        group.querySelectorAll('button').forEach((x) => x.classList.remove('is-active'));
        b.classList.add('is-active');
      });
    });
  });

  // ==========================================
  // WISHLIST STATE (localStorage)
  // ==========================================
  const WISHLIST_KEY = 'sprylo_wishlist_v1';
  const DEFAULT_WISHLIST = [
    {
      id: 'apple-homepod-2nd-gen-speaker',
      name: 'Apple HomePod 2nd Gen Speaker',
      price: 280,
      was: 329,
      badge: '-15%',
      stars: 128,
      img: 'https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?w=400&q=80&auto=format&fit=crop',
      url: '/wishlist/'
    },
    {
      id: 'apple-watch-series-9',
      name: 'Apple Watch Series 9',
      price: 680,
      was: null,
      badge: null,
      stars: 94,
      img: 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=400&q=80&auto=format&fit=crop',
      url: '/wishlist/'
    },
    {
      id: 'beats-studio-buds-pro',
      name: 'Beats Studio Buds Pro',
      price: 280,
      was: 320,
      badge: '-12%',
      stars: 64,
      img: 'https://images.unsplash.com/photo-1606220945770-b5b6c2c55bf1?w=400&q=80&auto=format&fit=crop',
      url: '/wishlist/'
    }
  ];

  function getWishlist() {
    try {
      const raw = localStorage.getItem(WISHLIST_KEY);
      if (raw === null) {
        localStorage.setItem(WISHLIST_KEY, JSON.stringify(DEFAULT_WISHLIST));
        return [...DEFAULT_WISHLIST];
      }
      const parsed = JSON.parse(raw);
      return Array.isArray(parsed) ? parsed : [];
    } catch (_) {
      return [...DEFAULT_WISHLIST];
    }
  }

  function saveWishlist(items) {
    try {
      localStorage.setItem(WISHLIST_KEY, JSON.stringify(items));
    } catch (_) {}
    updateWishlistHeader();
    renderWishlistPage();
    syncWishlistButtons();
  }

  function updateWishlistHeader() {
    const items = getWishlist();
    const wishlistBtn = document.querySelector('.icon-btn[aria-label="Wishlist"]');
    if (!wishlistBtn) return;

    wishlistBtn.setAttribute('href', '/wishlist/');

    let badge = wishlistBtn.querySelector('.count');
    if (!badge) {
      badge = document.createElement('span');
      badge.className = 'count';
      wishlistBtn.appendChild(badge);
    }
    badge.textContent = String(items.length);
  }

  function extractProductFromCard(card) {
    const nameEl = card.querySelector('.name');
    const nowEl = card.querySelector('.price .now') || card.querySelector('.price');
    const wasEl = card.querySelector('.price .was');
    const badgeEl = card.querySelector('.badge');
    const imgEl = card.querySelector('img');
    const linkEl = card.querySelector('a[href]');

    const name = ((nameEl && nameEl.textContent) || 'Sprylo Gadget').trim();
    const price = parseFloat(((nowEl && nowEl.textContent) || '0').replace(/[^0-9.]+/g, '')) || 0;
    const was = wasEl ? parseFloat(wasEl.textContent.replace(/[^0-9.]+/g, '')) : null;
    const id = slugify(name);

    return {
      id,
      name,
      price,
      was,
      badge: badgeEl ? badgeEl.textContent.trim() : null,
      stars: 42,
      img: (imgEl && (imgEl.currentSrc || imgEl.src)) || '',
      url: (linkEl && linkEl.getAttribute('href')) || '/wishlist/'
    };
  }

  function syncWishlistButtons() {
    const ids = new Set(getWishlist().map((x) => x.id));
    document.querySelectorAll('.product-card:not([data-wish-id])').forEach((card) => {
      const data = extractProductFromCard(card);
      const btn = card.querySelector('.wishlist');
      if (!btn) return;
      const active = ids.has(data.id);
      btn.classList.toggle('is-active', active);
      btn.style.opacity = active ? '1' : '';
      btn.style.color = active ? 'var(--rose)' : '';
    });
  }

  // Лайк / анлайк на карточках вне wishlist
  document.addEventListener('click', (e) => {
    const wishBtn = e.target.closest('.product-card:not([data-wish-id]) .wishlist');
    if (!wishBtn) return;
    e.preventDefault();
    e.stopPropagation();

    const card = wishBtn.closest('.product-card');
    if (!card) return;

    const item = extractProductFromCard(card);
    const items = getWishlist();
    const idx = items.findIndex((x) => x.id === item.id);

    if (idx >= 0) items.splice(idx, 1);
    else items.unshift(item);

    saveWishlist(items);
  });

  // Рендер сетки .wishlist-grid на странице wishlist.html
  function renderWishlistPage() {
    const grid = document.querySelector('.wishlist-grid');
    if (!grid) return;

    const items = getWishlist();
    const savedCountEl = document.querySelector('.wishlist-head .saved-count');
    if (savedCountEl) {
      savedCountEl.textContent = `${items.length} SAVED ${items.length === 1 ? 'ITEM' : 'ITEMS'}`;
    }

    if (!items.length) {
      grid.innerHTML = `
        <div style="grid-column: 1 / -1; text-align:center; padding:var(--s8) var(--s5); background:var(--bg); border:1px solid var(--rule); border-radius:var(--r-lg)">
          <h3 style="margin-bottom:var(--s2)">Your wishlist is empty</h3>
          <p style="color:var(--fg-mute); margin-bottom:var(--s4)">Save products you like and come back to them anytime.</p>
          <a href="/index.html" class="btn btn--indigo">Explore products →</a>
        </div>
      `;
      return;
    }

    grid.innerHTML = items.map((item) => `
      <article class="product-card" data-wish-id="${item.id}">
        <div class="img-wrap">
          ${item.badge ? `<span class="badge badge--sale">${item.badge}</span>` : ''}
          <button class="wishlist is-active" type="button" aria-label="Remove from wishlist">♥</button>
          <img src="${item.img}" alt="${item.name.replace(/"/g, '&quot;')}" />
        </div>
        <div class="stock"><span class="dot"></span> IN STOCK</div>
        <h3 class="name"><a href="${item.url}">${item.name}</a></h3>
        <div class="price">
          <span class="now">$${item.price}</span>
          ${item.was ? `<span class="was">$${item.was}</span>` : ''}
        </div>
        <div class="stars">★★★★★ <span class="count">(${item.stars || 48})</span></div>
        <button type="button" class="btn" data-move-to-cart="${item.id}">Add to cart</button>
      </article>
    `).join('');
  }

  // Клики внутри страницы wishlist.html
  const wishSection = document.querySelector('.wishlist-grid')?.closest('.section');
  if (wishSection) {
    wishSection.addEventListener('click', (e) => {
      const removeBtn = e.target.closest('.product-card[data-wish-id] .wishlist');
      if (removeBtn) {
        const id = removeBtn.closest('[data-wish-id]')?.getAttribute('data-wish-id');
        if (id) saveWishlist(getWishlist().filter((x) => x.id !== id));
        return;
      }

      // Нажимаешь Add to cart 1, 2 или 3 раза на одном товаре -> в корзине он 1 позицией с qty = 1, 2, 3
      const addBtn = e.target.closest('[data-move-to-cart]');
      if (addBtn) {
        const id = addBtn.getAttribute('data-move-to-cart');
        const item = getWishlist().find((x) => x.id === id);
        if (item) {
          addToCart(item);
          addBtn.textContent = 'Added ✓';
          setTimeout(() => { addBtn.textContent = 'Add to cart'; }, 900);
        }
        return;
      }

      const actionBtn = e.target.closest('.wishlist-head .actions button');
      if (actionBtn) {
        const label = actionBtn.textContent.trim().toLowerCase();
        if (label.includes('clear')) {
          saveWishlist([]);
        } else if (label.includes('move all')) {
          const items = getWishlist();
          if (!items.length) return;
          items.forEach((item) => addToCart(item));
          actionBtn.textContent = 'Moved ✓';
          setTimeout(() => { actionBtn.textContent = 'Move all to cart'; }, 900);
        }
      }
    });
  }

  // Initial sync
  updateCartBadge();
  renderCartPage();
  updateWishlistHeader();
  syncWishlistButtons();
  renderWishlistPage();
})();