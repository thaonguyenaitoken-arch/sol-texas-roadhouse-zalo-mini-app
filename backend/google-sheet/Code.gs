/**
 * Nhận đơn từ Zalo Mini App SOL và ghi vào Google Sheet.
 * Cách cài: mở Sheet > Tiện ích mở rộng > Apps Script, dán file này, chọn
 * Triển khai > Ứng dụng web (Thực thi: Tôi; Quyền truy cập: Bất kỳ ai).
 *
 * @OnlyCurrentDoc  (script chỉ được xem và sửa đúng Sheet này)
 */
const SHEET_INDEX = 0;
const MAX_BODY = 8000;
const MAX_PER_MINUTE = 20;

function doGet() {
  return reply_({ ok: true, service: 'sol-mini-app-orders' });
}

function doPost(e) {
  const body = (e && e.postData && e.postData.contents) || '';
  if (!body || body.length > MAX_BODY) return reply_({ ok: false, error: 'invalid_body' });

  let order;
  try {
    order = JSON.parse(body);
  } catch (err) {
    return reply_({ ok: false, error: 'invalid_json' });
  }
  const problem = validate_(order);
  if (problem) return reply_({ ok: false, error: problem });

  const lock = LockService.getScriptLock();
  if (!lock.tryLock(10000)) return reply_({ ok: false, error: 'busy' });
  try {
    const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheets()[SHEET_INDEX];
    // Gửi lại cùng mã đơn thì không ghi thêm dòng.
    const found = sheet.getRange('B:B').createTextFinder(order.orderId).matchEntireCell(true).findNext();
    if (found) return reply_({ ok: true, orderId: order.orderId, duplicate: true });
    if (!underRateLimit_()) return reply_({ ok: false, error: 'rate_limited' });

    sheet.appendRow(toRow_(order));
    SpreadsheetApp.flush();
    return reply_({ ok: true, orderId: order.orderId });
  } catch (err) {
    console.error(err);
    return reply_({ ok: false, error: 'write_failed' });
  } finally {
    lock.releaseLock();
  }
}

function validate_(o) {
  if (!o || typeof o !== 'object') return 'invalid_order';
  if (!/^SOL-\d{6}-[A-Z0-9]{6}$/.test(String(o.orderId))) return 'invalid_order_id';
  if (!String(o.customerName || '').trim()) return 'missing_name';
  if (!/^0\d{9}$/.test(String(o.phone))) return 'invalid_phone';
  const guests = Number(o.guests);
  if (Math.floor(guests) !== guests || guests < 1 || guests > 50) return 'invalid_guests';
  if (!Array.isArray(o.items) || !o.items.length || o.items.length > 50) return 'invalid_items';
  return '';
}

function toRow_(o) {
  const items = o.items.map(function (i) {
    return Number(i.quantity) + ' x ' + text_(i.name, 120) + (i.options ? ' (' + text_(i.options, 200) + ')' : '');
  }).join('\n');
  return [
    new Date(),
    o.orderId,
    'Mới',
    safe_(o.brand, 80),
    safe_(o.store, 120),
    safe_(o.customerName, 80),
    "'" + o.phone,
    Number(o.guests),
    safe_(o.scheduledAt, 40),
    safe_(items, 4000),
    Number(o.totalQuantity) || 0,
    Number(o.totalPrice) || 0,
    safe_(o.paymentMethod, 60),
    safe_(o.note, 500),
    o.userId ? "'" + text_(o.userId, 64) : '',
    safe_(o.appVersion, 30)
  ];
}

function text_(v, max) {
  return String(v === undefined || v === null ? '' : v).trim().slice(0, max);
}

/** Dấu ' ở đầu để Sheet luôn hiểu là chữ, không chạy thành công thức. */
function safe_(v, max) {
  const t = text_(v, max);
  return t ? "'" + t : '';
}

function underRateLimit_() {
  const cache = CacheService.getScriptCache();
  const key = 'n' + Math.floor(Date.now() / 60000);
  const n = Number(cache.get(key) || 0);
  if (n >= MAX_PER_MINUTE) return false;
  cache.put(key, String(n + 1), 120);
  return true;
}

function reply_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}
