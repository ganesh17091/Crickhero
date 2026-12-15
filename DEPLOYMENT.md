# Deployment Guide for CrickHero

This guide explains how to deploy the CrickHero application to Vercel and Render.

## Prerequisites

Before deploying, ensure you have:

1. A Supabase account and project set up
2. A GitHub account for repository hosting
3. Vercel and Render accounts
4. Node.js installed locally (for testing)

## Environment Variables Setup

### Supabase Configuration

1. Create a new Supabase project at [supabase.com](https://supabase.com)
2. Set up the database schema by running `supabase-schema.sql` in your Supabase SQL Editor
3. Get your Supabase URL and Anonymous Key from the Supabase dashboard:
   - Project Settings → API
   - Copy the "Project URL" as `NEXT_PUBLIC_SUPABASE_URL`
   - Copy the "Anonymous Key" as `NEXT_PUBLIC_SUPABASE_ANON_KEY`

### Environment Files

Create the following environment files in your project:

#### `.env` (in main directory)
```env
# Supabase Configuration
NEXT_PUBLIC_SUPABASE_URL=your_supabase_url_here
NEXT_PUBLIC_SUPABASE_ANON_KEY=your_supabase_anon_key_here

# API Base URL (if using a separate backend)
NEXT_PUBLIC_API_URL=http://localhost:8000

# App Configuration
NEXT_PUBLIC_APP_NAME=CrickHero Admin
```

#### `frontend/.env.local` (in frontend directory - DO NOT COMMIT THIS)
```env
NEXT_PUBLIC_SUPABASE_URL=your_supabase_url_here
NEXT_PUBLIC_SUPABASE_ANON_KEY=your_supabase_anon_key_here
NEXT_PUBLIC_APP_NAME=CrickHero Admin
```

## Deployment to Vercel

### 1. Prepare Your Repository

1. Push your code to a GitHub repository:
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/your-username/crickhero.git
git branch -M main
git push -u origin main
```

2. Create a new project in Vercel:
   - Sign in to [Vercel](https://vercel.com)
   - Click "New Project"
   - Select your GitHub repository

### 2. Configure Vercel Settings

1. In the Vercel dashboard, go to your project settings
2. Set the following environment variables:
   - `NEXT_PUBLIC_SUPABASE_URL` = your Supabase URL
   - `NEXT_PUBLIC_SUPABASE_ANON_KEY` = your Supabase Anonymous Key

3. Configure the build settings:
   - Build Command: `cd frontend && npm run build`
   - Output Directory: `.next`

4. Set the root directory to `/frontend`

### 3. Deploy

Click "Deploy" in Vercel and wait for the deployment to complete.

## Deployment to Render

### 1. Prepare Your Repository

1. Push your code to a GitHub repository (if not already done)
2. Create a new web service in Render:
   - Sign in to [Render](https://render.com)
   - Click "New Web Service"
   - Select your GitHub repository

### 2. Configure Render Settings

1. In the Render dashboard, go to your web service settings
2. Set the following environment variables:
   - `NEXT_PUBLIC_SUPABASE_URL` = your Supabase URL
   - `NEXT_PUBLIC_SUPABASE_ANON_KEY` = your Supabase Anonymous Key

3. Configure build and start commands:
   - Build Command: `cd frontend && npm install && npm run build`
   - Start Command: `cd frontend && npm run start`

4. Set the root directory to `/frontend`

### 3. Deploy

Click "Create Web Service" in Render and wait for the deployment to complete.

## Testing Your Deployment

After deployment:

1. Visit your deployed application URL
2. Verify that the application loads correctly
3. Test authentication functionality (if implemented)
4. Test database operations (teams, players, etc.)

## Troubleshooting

### Common Issues

1. **Environment Variables Not Loading**
   - Ensure environment variables are set in both Vercel and Render dashboards
   - Check that `.env.local` is not committed to the repository

2. **Database Connection Issues**
   - Verify Supabase URL and Anonymous Key are correct
   - Check that database schema has been created successfully
   - Ensure your Supabase project allows connections from your deployment

3. **Build Failures**
   - Make sure all dependencies are properly installed
   - Check that the build command matches your project structure
   - Verify node version compatibility

## Security Considerations

1. Never commit `.env.local` or any files containing sensitive information
2. Use Vercel and Render's environment variable management for secrets
3. Configure proper CORS settings in Supabase
4. Set up appropriate Row Level Security policies in your Supabase database

## Performance Optimization

1. Enable caching in your deployment settings
2. Optimize database queries in your Supabase functions
3. Use Next.js's built-in optimizations (image optimization, etc.)
4. Monitor and optimize bundle sizes

## Monitoring and Maintenance

1. Set up monitoring in both Vercel/Render dashboards
2. Configure error tracking (Sentry, etc.)
3. Regularly update dependencies
4. Monitor database performance and usage