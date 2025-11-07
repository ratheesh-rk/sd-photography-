# 🚀 Web3Forms Setup for SD Photography Contact Form

## ✅ **Why Web3Forms?**
- **No setup required** - works immediately
- **Free forever** for personal use
- **Sends emails directly** to sdphotographya@gmail.com
- **No server configuration** needed
- **Built-in spam protection**

## 🔧 **Setup Steps (5 minutes)**

### Step 1: Get Your Access Key
1. Go to [https://web3forms.com/](https://web3forms.com/)
2. Click "Get Access Key"
3. Enter your email: `sdphotographya@gmail.com`
4. Copy the generated access key

### Step 2: Update the Form
Replace the current contact form in `core_app/templates/core_app/home.html` with this:

```html
<form class="contact-form-fields" method="POST" action="https://api.web3forms.com/submit">
    <input type="hidden" name="access_key" value="YOUR-ACCESS-KEY-HERE">
    <input type="hidden" name="subject" value="New Contact Form Submission - SD Photography">
    <input type="hidden" name="from_name" value="SD Photography Website">
    
    <div class="form-row">
        <div class="form-group">
            <label for="name">Full Name *</label>
            <input type="text" id="name" name="name" class="form-control" placeholder="Your full name" required>
        </div>
        <div class="form-group">
            <label for="email">Email Address *</label>
            <input type="email" id="email" name="email" class="form-control" placeholder="your.email@example.com" required>
        </div>
    </div>
    
    <div class="form-row">
        <div class="form-group">
            <label for="phone">Phone Number</label>
            <input type="tel" id="phone" name="phone" class="form-control" placeholder="Your phone number (optional)">
        </div>
        <div class="form-group">
            <label for="wedding_date">Wedding Date</label>
            <input type="date" id="wedding_date" name="wedding_date" class="form-control">
        </div>
    </div>
    
    <div class="form-row">
        <div class="form-group">
            <label for="service_required">Service Required</label>
            <select id="service_required" name="service_required" class="form-control">
                <option value="">Select a service</option>
                <option value="wedding-photography">Wedding Photography</option>
                <option value="engagement-session">Engagement Session</option>
                <option value="pre-wedding-shoot">Pre-Wedding Shoot</option>
                <option value="portrait-session">Portrait Session</option>
                <option value="destination-wedding">Destination Wedding</option>
            </select>
        </div>
        <div class="form-group">
            <label for="wedding_venue">Wedding Venue</label>
            <input type="text" id="wedding_venue" name="wedding_venue" class="form-control" placeholder="Enter venue name or location">
        </div>
    </div>
    
    <div class="form-group">
        <label for="message">Message *</label>
        <textarea id="message" name="message" class="form-control" rows="5" placeholder="Tell us about your special day and any specific requirements..." required></textarea>
    </div>
    
    <!-- Honeypot spam protection -->
    <input type="text" name="botcheck" style="display: none;">
    
    <button type="submit" class="contact-submit-btn">
        <i class="fas fa-paper-plane"></i>
        Send Message
    </button>
</form>
```

### Step 3: Test the Form
1. Replace `YOUR-ACCESS-KEY-HERE` with your actual access key
2. Save the file
3. Test the form - it will work immediately!

## 🎯 **What Happens When Someone Submits:**

1. **Form Submission** → Data sent to Web3Forms
2. **Email Sent** → You receive email at `sdphotographya@gmail.com`
3. **Auto-Reply** → Person gets confirmation email
4. **Spam Protection** → Built-in honeypot protection

## 🔒 **Security Features:**
- Honeypot spam protection
- Rate limiting
- Email validation
- No server vulnerabilities

## 💰 **Cost:**
- **Free forever** for personal use
- No hidden fees
- No credit card required

## 🚫 **Remove Old Django Email Code:**
You can now remove:
- `core_app/email_utils.py`
- `core_app/templates/core_app/emails/`
- Email settings from `settings.py`
- Contact view from `views.py`

## ⚡ **Benefits:**
- ✅ **Works immediately** - no waiting
- ✅ **No server issues** - Web3Forms handles everything
- ✅ **Professional emails** - beautiful formatting
- ✅ **Reliable delivery** - 99.9% uptime
- ✅ **Mobile friendly** - works on all devices

This solution will work **immediately** and you'll start receiving emails at `sdphotographya@gmail.com` right away!

