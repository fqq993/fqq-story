/* ============ 内购模块（非消耗型买断） ============
 * 产品 ID: com.fqq.goodnightmoon.unlock
 * 原生 iOS：走 StoreKit，购买后永久解锁全部故事与古诗
 * Web 预览：默认全部解锁（方便本地预览）；加 ?paywall=1 可预览付费墙
 */
(function (global) {
  'use strict';

  var PRODUCT_ID = 'com.fqq.goodnightmoon.unlock';
  var LS_KEY = 'xinxin_unlocked';
  var FREE_COUNT = 5;
  var unlocked = false;
  var storeReady = false;
  var product = null;
  var listeners = [];
  var initialized = false;

  function isNative() {
    return !!(global.Capacitor && global.Capacitor.isNativePlatform &&
      global.Capacitor.isNativePlatform());
  }

  function loadLocal() {
    try { unlocked = localStorage.getItem(LS_KEY) === '1'; } catch (e) {}
  }

  function saveLocal(v) {
    try { localStorage.setItem(LS_KEY, v ? '1' : '0'); } catch (e) {}
  }

  function emit() {
    listeners.forEach(function (fn) {
      try { fn(unlocked); } catch (e) { console.warn('IAP listener error', e); }
    });
  }

  function setUnlocked(v, silent) {
    var changed = unlocked !== v;
    unlocked = v;
    saveLocal(v);
    if (changed && !silent) emit();
  }

  function initStore() {
    var C = global.CdvPurchase;
    if (!C) {
      console.warn('[IAP] CdvPurchase 未加载，内购不可用');
      return;
    }
    var store = C.store;
    var ProductType = C.ProductType;
    var Platform = C.Platform;
    var LogLevel = C.LogLevel;

    store.verbosity = LogLevel ? LogLevel.WARNING : 1;
    store.error(function (err) {
      console.warn('[IAP] error', err && err.code, err && err.message);
    });

    store.register({
      id: PRODUCT_ID,
      type: ProductType.NON_CONSUMABLE,
      platform: Platform.APPLE_APPSTORE
    });

    store.when()
      .productUpdated(function (p) {
        if (p.id === PRODUCT_ID) product = p;
        emit();
      })
      .approved(function (t) {
        // 无服务端校验时，approved 即视为有效，立即解锁并确认交易
        (t.products || []).forEach(function (pr) {
          if (pr.id === PRODUCT_ID) setUnlocked(true);
        });
        t.finish();
      })
      .verified(function (r) {
        setUnlocked(true);
        r.finish();
      })
      .receiptUpdated(function () {
        if (store.owned(PRODUCT_ID, Platform.APPLE_APPSTORE)) setUnlocked(true);
      });

    store.initialize([Platform.APPLE_APPSTORE]).then(function () {
      storeReady = true;
      // 已购检查（本地标记丢失时仍可识别）
      if (store.owned(PRODUCT_ID, Platform.APPLE_APPSTORE)) setUnlocked(true);
      store.update();
      emit();
    }).catch(function (e) {
      console.warn('[IAP] initialize failed', e);
    });
  }

  function init(onChange) {
    if (typeof onChange === 'function') listeners.push(onChange);
    if (initialized) { emit(); return; }
    initialized = true;
    loadLocal();

    if (!isNative()) {
      // 浏览器预览：默认全解锁；?paywall=1 时保持未解锁以预览付费墙
      var forcePaywall = /[?&]paywall=1/.test(location.search);
      if (!forcePaywall) unlocked = true;
      storeReady = true;
      emit();
      return;
    }

    // 原生环境：CdvPurchase 由 cordova_plugins.js 同步注入，DOMContentLoaded 后即可用
    var tried = false;
    function setup() {
      if (tried || storeReady) return;
      if (!global.CdvPurchase) return; // 模块还没加载，等下一次重试
      tried = true;
      try { initStore(); } catch (e) { console.warn('[IAP] setup failed', e); }
    }
    function boot() {
      setup();
      // 重试机制：cordova 模块注入稍慢时兜底
      var tries = 0;
      var timer = setInterval(function () {
        if (storeReady || !global.Capacitor || !global.Capacitor.isNativePlatform()) {
          clearInterval(timer);
        } else if (!tried && ++tries < 20) {
          setup();
        } else if (tries >= 20) {
          clearInterval(timer);
          console.warn('[IAP] CdvPurchase 加载超时');
        }
      }, 250);
    }
    if (document.readyState === 'complete' || document.readyState === 'interactive') {
      setTimeout(boot, 0);
    } else {
      document.addEventListener('DOMContentLoaded', boot, false);
      document.addEventListener('deviceready', setup, false);
    }
    emit();
  }

  function purchase() {
    if (!isNative()) { setUnlocked(true); return Promise.resolve(true); }
    var C = global.CdvPurchase;
    if (!C || !storeReady) return Promise.reject(new Error('商店未就绪，请稍后重试'));
    var p = product || C.store.get(PRODUCT_ID, C.Platform.APPLE_APPSTORE,
      C.ProductType.NON_CONSUMABLE);
    if (!p) return Promise.reject(new Error('未获取到商品信息'));
    var offer = p.getOffer ? p.getOffer() : (p.offers && p.offers[0]);
    if (!offer) return Promise.reject(new Error('未获取到价格'));
    offer.order();
    return Promise.resolve(true);
  }

  function restore() {
    if (!isNative()) { setUnlocked(true); return; }
    var C = global.CdvPurchase;
    if (C && storeReady) C.store.restorePurchases();
  }

  function priceLabel() {
    if (product && product.pricing && product.pricing.price) return product.pricing.price;
    return '¥1.80';
  }

  global.IAP = {
    init: init,
    purchase: purchase,
    restore: restore,
    isUnlocked: function () { return unlocked; },
    isNative: isNative,
    isReady: function () { return storeReady; },
    priceLabel: priceLabel,
    FREE_COUNT: FREE_COUNT,
    PRODUCT_ID: PRODUCT_ID
  };
})(window);
