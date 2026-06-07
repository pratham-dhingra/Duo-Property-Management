# Form Submission Debugging Guide

## If you see "Please fix the highlighted fields and try again" error:

### Step 1: Open Browser Developer Tools
1. **Windows**: Press `F12` or `Ctrl + Shift + I`
2. **Mac**: Press `Cmd + Option + I`

### Step 2: Enable Network Logging
- Click the **Network** tab
- Make sure recording is ON (red circle should be visible)
- Leave Network tab open

### Step 3: Fill Out the Form
Complete all required fields on the service request form:
- ✓ Full Name
- ✓ Email
- ✓ Phone
- ✓ Service Required (should be pre-selected)
- ✓ Category
- ✓ Property Address
- ✓ Unit Number
- ✓ Description
- ✓ Preferred Access Time

### Step 4: Submit and Check Network
1. Click the Submit button
2. Look in the Network tab for a POST request to `/submit/maintenance/`
3. Right-click it → Select **Copy → Copy as cURL**
4. Paste that cURL command here in your next message

### Step 5: Check Error Details
1. Go to **Console** tab
2. Look for any red error messages
3. Screenshot and share the error message

### Step 6: Inspect Form Validation
1. Right-click on the form field that shows error → **Inspect**
2. Look for:
   - `aria-invalid="true"` (indicates validation error)
   - `required` attribute on empty fields
   - Any red border styling

### Step 7: Test in Different Browser
Try these browsers to eliminate browser-specific issues:
- [ ] Chrome/Edge (if currently using Firefox)
- [ ] Firefox (if currently using Chrome/Edge)
- [ ] Incognito/Private browsing mode (to bypass cache)

## Information to Share When Reporting Issues:

**Please send us:**
1. The cURL command from Network tab (contains exact form data being sent)
2. Screenshot of browser console errors
3. Which browser + version you're using
4. Whether this happens in Incognito mode too
5. The exact error message shown on screen

## Common Issues to Check:

❌ **Required field missing?**
- Check if form.required is being ignored
- Verify field value isn't just whitespace

❌ **Email validation failing?**
- Make sure email format is: `user@domain.com`
- No spaces at start/end

❌ **Phone number validation failing?**
- Ensure it's entered as: `+91XXXXXXXXXX` or `91XXXXXXXXXX` or `XXXXXXXXXX`
- Remove spaces and dashes

❌ **Category not selected?**
- Verify dropdown shows selected value before submit
- Try re-selecting if unclear

## Still Not Working?

If the form still shows errors after checking all above:

**Option 1: Try Clearing Cache**
```
Windows: Ctrl + Shift + Delete
Mac: Cmd + Shift + Delete
```
Then: Select "All time" → Clear → Refresh page

**Option 2: Use Incognito Mode**
- Open a Private/Incognito window
- Go to the site fresh
- Try submitting again

**Option 3: Contact Support**
Send us:
- The cURL command from Network tab
- Console screenshot
- Your browser version
- Steps you took before the error appeared
