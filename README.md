# VibeXplore - Heritage & Spiritual Journeys Platform

VibeXplore is a comprehensive Next.js application for planning pilgrimage and cultural tourism trips across India, with special focus on Tamil Nadu destinations.

## Features

### Core Modules
- **Home/Dashboard**: Hero section with search and featured destinations
- **Authentication**: Secure signup/login with JWT tokens
- **Explore Module**: Browse destinations with filters by type, district, and state
- **Place Details**: Comprehensive information including maps, descriptions in English & Tamil
- **Itinerary Builder**: Create multi-destination trip plans with day-wise organization
- **Budget Planner**: Track expenses with pie charts and bar charts comparing estimated vs actual
- **Booking Interface**: Mock booking system for hotels, transport, and tours
- **Admin Dashboard**: Manage destinations and view analytics
- **Offline Support**: Progressive Web App with offline capabilities

### User Features
- Multi-language support (English & Tamil)
- Responsive design for mobile and desktop
- Personalized user profiles
- Save and edit itineraries
- Budget tracking and comparisons
- PWA installation support
- Offline access to cached data

## Tech Stack

- **Framework**: Next.js 15 with App Router
- **Frontend**: React 19, TypeScript, Tailwind CSS v4
- **Backend**: Next.js API Routes
- **Database**: SQLite with better-sqlite3
- **Charts**: Recharts for visualizations
- **UI Components**: shadcn/ui

## Project Structure

\`\`\`
app/
├── page.tsx                 # Home page
├── layout.tsx              # Root layout
├── globals.css             # Global styles with design tokens
├── auth/                   # Authentication pages
│   ├── login/page.tsx
│   └── signup/page.tsx
├── explore/                # Place exploration
│   └── page.tsx
├── places/                 # Place details
│   └── [id]/page.tsx
├── dashboard/              # User dashboard
│   └── page.tsx
├── itinerary/              # Itinerary management
│   ├── create/page.tsx
│   ├── [id]/page.tsx
│   └── [id]/budget/page.tsx
├── booking/                # Booking interface
│   └── page.tsx
├── admin/                  # Admin dashboard
│   └── page.tsx
└── api/                    # API routes
    ├── auth/login/route.ts
    ├── auth/signup/route.ts
    ├── places/route.ts
    ├── places/[id]/route.ts
    ├── filters/route.ts
    ├── itineraries/route.ts
    └── itineraries/[id]/route.ts

components/
├── ui/                     # shadcn UI components
├── navbar.tsx              # Navigation component
└── localization.tsx        # i18n support

lib/
├── db.ts                   # Database initialization
├── seedData.ts             # Sample data seeding
└── auth.ts                 # Authentication utilities

public/
├── manifest.json           # PWA manifest
└── images/                 # Place images

scripts/
└── init-db.ts             # Database initialization script
\`\`\`

## Setup & Installation

### 1. Install Dependencies
\`\`\`bash
npm install
\`\`\`

### 2. Initialize Database
\`\`\`bash
npm run dev
\`\`\`
The database will be automatically initialized with seed data on first run.

### 3. Access the Application
- Open http://localhost:3000
- Home page with featured destinations
- Click "Explore Now" to browse all places
- Sign up to create itineraries and bookings

## Demo Credentials

For testing authentication:
- Email: demo@example.com
- Password: demo123

## Database Schema

### Users Table
- id, email, password, name, createdAt

### Places Table
- id, name, nameTA, type, district, state, latitude, longitude, description, descriptionTA, timings, entryFee, image, createdAt

### Itineraries Table
- id, userId, title, startDate, endDate, createdAt

### Itinerary Places Table
- id, itineraryId, placeId, dayNumber, sequenceOrder

### Budget Items Table
- id, itineraryId, category, estimatedCost, actualCost

### Bookings Table
- id, userId, itineraryId, type, details, totalCost, status, createdAt

## Key Features Implementation

### Authentication
- Signup with email, password, and name
- Login with email and password
- JWT token generation for sessions
- Password hashing with SHA256

### Place Management
- 9 seed destinations (5 in Tamil Nadu, 4 pan-India)
- Filterable by type, district, state
- Bilingual descriptions (English & Tamil)
- Entry fees and timings

### Itinerary Planning
- Select multiple places
- Organize by day
- Reorder places within itinerary
- View itinerary summary

### Budget Planning
- Add budget categories (transport, food, accommodation, etc.)
- Track estimated vs actual costs
- Visual breakdowns with Recharts
- Calculate differences and percentages

### Booking System
- Mock hotels, transport, and tour bookings
- Add to cart functionality
- Checkout with guest details
- Confirmation messages

### Admin Dashboard
- View total places and statistics
- Pie chart of places by type
- Bar chart of places by state
- Table view of all destinations

### Localization
- English and Tamil language toggle
- Bilingual place descriptions
- UI translations for common elements

## PWA & Offline Features

- Manifest.json configuration for installability
- Service worker support for offline access
- Cached data display when offline
- Offline notification message
- Works on mobile and desktop

## Future Enhancements

- Real-time crowd data integration
- Google Maps API integration for route optimization
- Payment gateway integration (Razorpay)
- Chatbot recommendations
- Dark mode support
- Push notifications
- Social sharing features
- User reviews and ratings
- Advanced analytics
- Multiple payment options

## Performance Optimizations

- Responsive design with Tailwind CSS
- Optimized images with next/image
- API route efficiency
- Database indexing
- Client-side caching
- Minimal dependencies

## Design System

### Color Palette
- **Primary**: Saffron (#ea580c) - Warm spiritual color
- **Secondary**: Beige (#d4a574) - Earthy tone
- **Accent**: Teal (#14b8a6) - Fresh accent
- **Neutrals**: Whites, grays, and blacks

### Typography
- **Sans**: Geist font family
- **Mono**: Geist Mono for code

### Components
- Card-based layouts
- Flexbox for most layouts
- Tailwind utility classes
- Semantic HTML

## Deployment

The application is ready to be deployed to Vercel with:
\`\`\`bash
vercel deploy
\`\`\`

Environment variables (if needed):
\`\`\`
DATABASE_URL=./vibexplore.db
NODE_ENV=production
\`\`\`

## Support

For issues, feature requests, or questions, please refer to the project documentation or contact the development team.

## License

This project is developed as a student initiative for learning and practical application development.
