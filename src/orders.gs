// Runs on every Brooks Orders form submission. Adds one row per pair to 'Order Here'.
const TARGET_ID = '1LDJxifjKkzxuDQtr7fPu-IjSwqnBu71LtaZ3PK1DUm4';
const FIRST_ROW = 18;
const PHONE_COL = 18; // column R 'Phone' on Order Here (Q is Tracking #)

function onFormSubmit(e) {
  const name = String(e.namedValues['Name'][0]).trim();
  const lines = String(e.namedValues['Order'][0]).split(/\r?\n/);
  const field = (key) => {
    const l = lines.find(x => x.startsWith(key + ' | '));
    return l ? l.slice(key.length + 3).trim() : '';
  };
  const items = lines.filter(l => l.startsWith('ITEM | ')).map(l => l.slice(7).split(' | ').map(s => s.trim()));
  if (!name || !items.length) return;

  const ship = field('SHIP') || 'AC';
  const phone = field('PHONE');
  const sub = field('SUB') === 'no' ? 'No' : 'Yes';
  const shipCost = parseFloat(field('SHIPCOST').replace(/[^0-9.]/g, '')) || 0;
  const perPair = shipCost / items.length;

  const sheet = SpreadsheetApp.openById(TARGET_ID).getSheetByName('Order Here');
  const lock = LockService.getScriptLock();
  lock.waitLock(30000);
  try {
    const colA = sheet.getRange(FIRST_ROW, 1, sheet.getMaxRows() - FIRST_ROW + 1, 1).getValues();
    let row = FIRST_ROW + colA.findIndex(r => r[0] === '');
    if (row < FIRST_ROW) row = sheet.getMaxRows() + 1;

    items.forEach(it => {
      const [shoe, g, size, width, colors, price] = it;
      const standard = ['D', 'B', 'Standard', ''].includes(width);
      const sizeText = size + ' ' + g + (standard ? '' : ' ' + width);
      const picks = colors.split(/\s*;\s*/).filter(Boolean);
      const anyColor = picks.includes('ANY COLOR');
      const cs = picks.filter(c => c !== 'ANY COLOR');
      const p = parseFloat(price.replace(/[^0-9.]/g, ''));
      const hasPrice = !isNaN(p) && price !== 'TBD';
      const shipTxt = '$' + perPair.toFixed(2);
      sheet.getRange(row, 1, 1, 16).setValues([[
        name, shoe, sizeText, cs[0] || '', cs[1] || '', cs[2] || '',
        sub === 'Yes' && anyColor ? 'Yes (any color)' : sub, ship,
        '', '', hasPrice ? '$' + p.toFixed(2) : 'TBD', shipTxt,
        hasPrice ? '$' + (p + perPair).toFixed(2) : 'TBD', 'No', '', 'Submitted'
      ]]);
      if (phone) sheet.getRange(row, PHONE_COL).setValue("'" + phone);
      row++;
    });
  } finally {
    lock.releaseLock();
  }
}
