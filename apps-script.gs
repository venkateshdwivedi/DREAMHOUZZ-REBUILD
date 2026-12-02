/**
 * DreamHouzz — enquiry form backend (Google Apps Script).
 * Architecture & Interiors, No 641, 1st floor, 1st cross, RBI Layout,
 * JP Nagar 7th Phase, Bangalore 560078 · +91 7795749218
 *
 * Setup (5 minutes, on DREAMHOUZZ's Google account so they own the leads):
 * 1. Create a Google Sheet named "DreamHouzz leads". Extensions -> Apps Script.
 * 2. Paste this file, set NOTIFY_EMAIL below, Save.
 * 3. Deploy -> New deployment -> type "Web app".
 *      Execute as: Me    Who has access: Anyone
 * 4. Copy the web-app URL and paste it into FORM_ENDPOINT in index.html
 *    (near the top of the <script> block at the bottom of the page).
 * 5. Submit a test from the site; a row should appear and an email arrive.
 */
const NOTIFY_EMAIL = 'contact@dreamhouzz.co.in';
const SHEET_NAME = 'Leads';
const HEADERS = ['Time', 'Name', 'Phone', 'Service', 'Message', 'Finish liked', 'Page'];

function doPost(e) {
  const p = (e && e.parameter) || {};
  const phone = String(p.phone || '').replace(/\D/g, '').slice(-10);
  if (!p.name || phone.length !== 10 || p.company) {
    return ContentService.createTextOutput('ignored');
  }

  const ss = SpreadsheetApp.getActiveSpreadsheet();
  const sheet = ss.getSheetByName(SHEET_NAME) || ss.insertSheet(SHEET_NAME);
  if (sheet.getLastRow() === 0) sheet.appendRow(HEADERS);

  const clean = (v) => String(v || '').slice(0, 600).replace(/^[=+\-@]/, "'$&"); // block formula injection
  sheet.appendRow([
    new Date(),
    clean(p.name),
    "'" + phone,
    clean(p.service),
    clean(p.message),
    clean(p.finish),
    clean(p.page),
  ]);

  MailApp.sendEmail({
    to: NOTIFY_EMAIL,
    subject: 'New enquiry (DreamHouzz): ' + clean(p.name) + ' (' + phone + ')',
    body:
      'Name: ' + p.name + '\n' +
      'Phone: ' + phone + '  ->  tel:+91' + phone + '\n' +
      'Service: ' + (p.service || '-') + '\n' +
      'Finish liked in the 3D picker: ' + (p.finish || '-') + '\n\n' +
      'Message:\n' + (p.message || '-') + '\n\n' +
      'Page: ' + (p.page || '-') + '\n' +
      'WhatsApp: https://wa.me/91' + phone,
  });

  return ContentService.createTextOutput('ok');
}
