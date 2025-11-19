# Page Section Templates Guide

## Overview
Page sections allow you to create dynamic, editable content for different pages without modifying templates. Each section uses JSON content for flexibility.

---

## Available Templates

### 1. HOME PAGE

#### Hero Banner (`hero_banner`)
**Section Type:** Hero  
**Purpose:** Main banner with call-to-action

**Content Structure:**
```json
{
  "title": "Welcome to Our Clinic",
  "subtitle": "Providing Quality Healthcare Services",
  "description": "We are dedicated to providing exceptional medical care...",
  "button_text": "Book Appointment",
  "button_link": "/book-appointment",
  "background_image": "assets/img/hero-bg.jpg"
}
```

**Usage:**
- Main headline and tagline
- Call-to-action button
- Background image
- Hero description text

---

#### Features Grid (`features_grid`)
**Section Type:** Features  
**Purpose:** Highlight key features/benefits

**Content Structure:**
```json
{
  "title": "Why Choose Us",
  "features": [
    {
      "icon": "bi-heart-pulse",
      "title": "Expert Doctors",
      "description": "Highly qualified medical professionals"
    },
    {
      "icon": "bi-clock",
      "title": "24/7 Service",
      "description": "Round-the-clock medical care"
    }
  ]
}
```

**Bootstrap Icons Available:**
- `bi-heart-pulse` - Medical/health
- `bi-clock` - Time/24-7
- `bi-shield-check` - Security/trust
- `bi-people` - Community/patients
- `bi-hospital` - Hospital
- `bi-bandaid` - Treatment
- `bi-capsule` - Medication

---

#### Services List (`services_list`)
**Section Type:** Services  
**Purpose:** Display available medical services

**Content Structure:**
```json
{
  "title": "Our Medical Services",
  "subtitle": "Comprehensive Healthcare Solutions",
  "description": "We offer a wide range of medical services..."
}
```

**Note:** This section typically pulls services from the Services database.

---

### 2. ABOUT PAGE

#### About Intro (`about_intro`)
**Section Type:** About  
**Purpose:** Introduction and statistics

**Content Structure:**
```json
{
  "title": "About Our Clinic",
  "subtitle": "Excellence in Healthcare",
  "description": "Founded with a mission to provide accessible...",
  "image": "assets/img/about.jpg",
  "stats": [
    {"number": "15+", "label": "Years of Service"},
    {"number": "50+", "label": "Expert Doctors"},
    {"number": "10000+", "label": "Happy Patients"},
    {"number": "24/7", "label": "Emergency Care"}
  ]
}
```

**Features:**
- Company history
- Key statistics
- Supporting image
- Credibility metrics

---

#### Mission & Vision (`mission_vision`)
**Section Type:** Mission  
**Purpose:** Company mission, vision, values

**Content Structure:**
```json
{
  "mission": {
    "title": "Our Mission",
    "text": "To provide compassionate, high-quality healthcare..."
  },
  "vision": {
    "title": "Our Vision",
    "text": "To be the leading healthcare provider..."
  },
  "values": [
    "Compassion",
    "Excellence",
    "Integrity",
    "Innovation",
    "Patient-Centered Care"
  ]
}
```

**Use Cases:**
- Company philosophy
- Core values
- Future goals
- Brand positioning

---

#### Team Intro (`team_intro`)
**Section Type:** Team  
**Purpose:** Team section header

**Content Structure:**
```json
{
  "title": "Meet Our Team",
  "description": "Our team of highly skilled medical professionals..."
}
```

**Note:** This typically appears before the doctors list from the database.

---

### 3. SERVICES PAGE

#### Page Header (`page_header`)
**Section Type:** Header  
**Purpose:** Page introduction

**Content Structure:**
```json
{
  "title": "Our Services",
  "subtitle": "Comprehensive Medical Care",
  "description": "We provide a full spectrum of medical services..."
}
```

**Usage:**
- Page title
- Brief description
- Service overview

---

### 4. CONTACT PAGE

#### Contact Details (`contact_details`)
**Section Type:** Contact Info  
**Purpose:** Contact information display

**Content Structure:**
```json
{
  "title": "Get In Touch",
  "description": "We're here to help. Contact us for appointments...",
  "address": "123 Medical Center Drive, City, State 12345",
  "phone": "+1 (555) 123-4567",
  "email": "info@clinic.com",
  "hours": {
    "weekdays": "Monday - Friday: 8:00 AM - 8:00 PM",
    "saturday": "Saturday: 9:00 AM - 5:00 PM",
    "sunday": "Sunday: Closed (Emergency services available)"
  }
}
```

**Information Displayed:**
- Physical address
- Phone number
- Email address
- Business hours

---

#### Location Map (`location_map`)
**Section Type:** Map  
**Purpose:** Google Maps embed

**Content Structure:**
```json
{
  "title": "Our Location",
  "map_embed": "https://www.google.com/maps/embed?pb=...",
  "directions": "Easy access from downtown via Highway 101"
}
```

**Getting Map Embed:**
1. Go to Google Maps
2. Search for your location
3. Click "Share" → "Embed a map"
4. Copy the iframe src URL

---

## Creating New Page Sections

### Via Django Admin:

1. **Navigate to Admin:**
   - Login as admin
   - Go to `/admin/content/pagesection/add/`

2. **Fill Required Fields:**
   - **Page Name:** `home`, `about`, `services`, `contact`
   - **Section Type:** `Hero`, `Features`, `About`, etc.
   - **Template Choice:** Choose from list above
   - **Order:** Number (1, 2, 3...) to control display order
   - **Content:** JSON object (see examples above)
   - **Is Active:** Check to display on website

3. **Save and View:**
   - Click "Save"
   - View on the respective page

---

### Via Dashboard:

1. **Navigate:**
   - Login as admin
   - Dashboard → "Pages" section

2. **Quick Actions:**
   - Click "Add Page Section"
   - Or use "Manage Sections" for specific pages
   - Or use quick template cards

---

## JSON Content Tips

### Valid JSON Format:
- Use double quotes `"` not single quotes `'`
- No trailing commas
- Escape special characters
- Arrays use `[]`, objects use `{}`

### Example Valid JSON:
```json
{
  "title": "Welcome",
  "items": ["Item 1", "Item 2"],
  "nested": {
    "key": "value"
  }
}
```

### Common Mistakes:
```json
{
  "title": 'Wrong',     // ❌ Single quotes
  "items": [1, 2,],     // ❌ Trailing comma
  "text": "Don't"       // ❌ Unescaped quote (use "Don\'t" or "Don't")
}
```

---

## Content Fields by Template

### Text Content:
- `title` - Main heading
- `subtitle` - Secondary heading
- `description` - Paragraph text
- `text` - General text content

### Links:
- `button_text` - Button label
- `button_link` - URL (internal `/page` or external `https://...`)

### Images:
- `image` - Path to image file
- `background_image` - Background image path
- Use: `assets/img/filename.jpg` or upload to media

### Icons:
- `icon` - Bootstrap icon class (`bi-heart-pulse`, etc.)
- Browse: https://icons.getbootstrap.com/

### Lists/Arrays:
- `features` - Array of feature objects
- `stats` - Array of statistic objects
- `values` - Array of text values

---

## Order and Display

### Section Order:
Sections display in ascending order number:
- Order 1 → Top of page
- Order 2 → Second
- Order 3 → Third
- etc.

### Reordering:
1. Edit section in admin
2. Change "Order" number
3. Save
4. Sections automatically reorder on page

### Visibility:
- **Is Active = True:** Section displays
- **Is Active = False:** Section hidden

---

## Best Practices

### 1. Consistent Naming:
- Use clear section types
- Keep template choices descriptive
- Use consistent page names

### 2. Order Gaps:
- Use order: 10, 20, 30 instead of 1, 2, 3
- Allows inserting sections later without renumbering

### 3. Content Length:
- Titles: 3-7 words
- Subtitles: 5-10 words
- Descriptions: 2-3 sentences

### 4. Images:
- Use optimized images (< 500KB)
- Recommended sizes:
  - Hero: 1920x1080px
  - Features: 512x512px
  - About: 800x600px

### 5. Testing:
- Preview on desktop and mobile
- Check JSON validity
- Verify images load
- Test links work

---

## Examples by Use Case

### Creating Hero Section:
```
Page Name: home
Section Type: Hero
Template Choice: hero_banner
Order: 10
Content:
{
  "title": "Welcome to City Medical Center",
  "subtitle": "Your Health, Our Priority",
  "description": "Expert care with compassion since 2010",
  "button_text": "Schedule Appointment",
  "button_link": "/book-appointment",
  "background_image": "assets/img/hero-bg.jpg"
}
```

### Creating Features Section:
```
Page Name: home
Section Type: Features
Template Choice: features_grid
Order: 20
Content:
{
  "title": "Why Choose Us",
  "features": [
    {
      "icon": "bi-hospital",
      "title": "Modern Facilities",
      "description": "State-of-the-art medical equipment"
    },
    {
      "icon": "bi-people",
      "title": "Expert Team",
      "description": "Board-certified physicians"
    },
    {
      "icon": "bi-clock",
      "title": "24/7 Available",
      "description": "Emergency services anytime"
    }
  ]
}
```

---

## Troubleshooting

### Section Not Displaying:
- ✅ Check "Is Active" is enabled
- ✅ Verify JSON is valid
- ✅ Confirm page name matches
- ✅ Check order number

### Images Not Loading:
- ✅ Verify image path
- ✅ Check file exists in media folder
- ✅ Use correct path format
- ✅ File permissions

### JSON Errors:
- ✅ Use JSON validator
- ✅ Check quotes and commas
- ✅ Verify bracket matching
- ✅ Escape special characters

---

## Pre-loaded Templates

The following templates are pre-created and ready to edit:

### Home Page (3 sections):
1. Hero Banner
2. Features Grid
3. Services List

### About Page (3 sections):
1. About Intro
2. Mission & Vision
3. Team Intro

### Services Page (1 section):
1. Page Header

### Contact Page (2 sections):
1. Contact Details
2. Location Map

**Edit these via:**
- `/admin/content/pagesection/` in Django Admin
- Dashboard → Pages section
- Click edit icon next to each section

---

## Future Template Ideas

Additional templates you can create:

1. **Testimonials** (`testimonials_slider`)
   - Patient reviews
   - Star ratings
   - Carousel display

2. **FAQ** (`faq_accordion`)
   - Common questions
   - Expandable answers
   - Searchable

3. **Pricing** (`pricing_table`)
   - Service packages
   - Price comparison
   - Feature lists

4. **Gallery** (`photo_gallery`)
   - Image grid
   - Lightbox view
   - Categories

5. **CTA Banner** (`call_to_action`)
   - Promotional banner
   - Action button
   - Highlight offers

---

## Managing Content

### Update Existing Section:
1. Dashboard → Pages
2. Find section in table
3. Click edit (pencil icon)
4. Modify content JSON
5. Save changes

### Add New Section:
1. Dashboard → Pages
2. Click "Add Page Section"
3. Fill all fields
4. Set appropriate order
5. Save and activate

### Delete Section:
1. Dashboard → Pages
2. Find section
3. Click delete (trash icon)
4. Confirm deletion

### Reorder Sections:
1. Edit each section
2. Change order numbers
3. Save each
4. Refresh page to see new order

---

## API Integration (Future)

Sections can be fetched via API for frontend apps:

```
GET /api/page-sections/?page_name=home
GET /api/page-sections/?page_name=about&is_active=true
```

Response format:
```json
[
  {
    "id": 1,
    "page_name": "home",
    "section_type": "Hero",
    "template_choice": "hero_banner",
    "content": {...},
    "order": 10,
    "is_active": true
  }
]
```

---

**Need Help?**
- Check Django Admin for field descriptions
- View existing sections for examples
- Validate JSON at jsonlint.com
- Test sections with is_active=False first
