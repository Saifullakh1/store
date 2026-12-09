// Корзина и избранное без перезагрузки страницы.
// Ловим отправку форм с атрибутом data-ajax, отправляем их через fetch
// и обновляем нужные цифры на странице — пользователь остаётся на месте.

function setText(selector, value) {
  document.querySelectorAll(selector).forEach((el) => { el.textContent = value; });
}

document.addEventListener('submit', async (event) => {
  const form = event.target;
  if (!form.hasAttribute('data-ajax')) return;

  const button = event.submitter;
  // "Buy now" должен перейти в корзину — его не трогаем
  if (button && button.name === 'next') return;

  event.preventDefault();

  // "Очистить": сначала спрашиваем, уверен ли пользователь
  if (form.dataset.confirm && !window.confirm(form.dataset.confirm)) return;

  // у сердечка на странице товара свой адрес (formaction)
  const url = button && button.hasAttribute('formaction') ? button.formAction : form.action;

  let data;
  try {
    const response = await fetch(url, {
      method: 'POST',
      body: new FormData(form, button),
      headers: { 'X-Requested-With': 'XMLHttpRequest' },
    });
    if (!response.ok) throw new Error(response.status);
    data = await response.json();
  } catch (error) {
    window.location.reload();
    return;
  }

  // 1. цифры в шапке и на странице
  setText('a[aria-label="Cart"] .count', data.cart_count);
  setText('a[aria-label="Wishlist"] .count', data.favorites_count);
  setText('[data-cart-count]', data.cart_count);
  setText('[data-favorites-count]', data.favorites_count);

  // 2. кнопки "Очистить корзину" / "Очистить избранное"
  if (data.cleared) {
    const layout = document.querySelector('.cart-layout');
    if (layout) {
      layout.remove();
      document.querySelector('[data-cart-empty]').hidden = false;
    }
    if (form.hasAttribute('data-favorites-clear')) {
      document.querySelectorAll('.product-card').forEach((card) => card.remove());
      form.remove();
      document.querySelector('[data-favorites-empty]').hidden = false;
    }
    return;
  }

  // 3. сердечко (избранное)
  if ('in_favorites' in data) {
    if (form.hasAttribute('data-remove-card') && !data.in_favorites) {
      // на странице "Избранное" убираем карточку
      form.closest('.product-card').remove();
      if (!document.querySelector('.product-card')) {
        document.querySelector('[data-favorites-empty]').hidden = false;
        const clearForm = document.querySelector('[data-favorites-clear]');
        if (clearForm) clearForm.remove();
      }
      return;
    }
    if (button) {
      button.textContent = data.in_favorites ? '♥' : '♡';
      button.style.color = data.in_favorites ? 'var(--rose)' : '';
      if (button.classList.contains('wishlist')) button.style.opacity = data.in_favorites ? '1' : '';
    }
    return;
  }

  // 4. строка на странице корзины (кнопки −, +, ✕)
  const row = document.querySelector(`[data-cart-row="${data.product_id}"]`);
  if (row && form.closest('[data-cart-row]')) {
    if (data.quantity === 0) {
      row.remove();
    } else {
      row.querySelector('[data-quantity]').value = data.quantity;
      row.querySelector('[data-subtotal]').textContent = data.subtotal;
    }
    setText('[data-total]', data.total);

    if (data.cart_count === 0) {
      const layout = document.querySelector('.cart-layout');
      if (layout) layout.remove();
      document.querySelector('[data-cart-empty]').hidden = false;
    }
    return;
  }

  // 5. кнопка "Order now" / "Add to cart": на секунду показываем, что товар добавлен
  if (button) {
    const oldText = button.textContent;
    button.textContent = 'Добавлено ✓';
    button.disabled = true;
    setTimeout(() => { button.textContent = oldText; button.disabled = false; }, 1200);
  }
});
