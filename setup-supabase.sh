#!/bin/bash

echo "Setting up Supabase configuration for CrickHero"

# Check if .env.local exists in frontend directory
if [ ! -f "frontend/.env.local" ]; then
    echo "Creating .env.local file..."
    touch "frontend/.env.local"
fi

# Add Supabase environment variables
echo "NEXT_PUBLIC_SUPABASE_URL=your_supabase_url" >> "frontend/.env.local"
echo "NEXT_PUBLIC_SUPABASE_ANON_KEY=your_supabase_anon_key" >> "frontend/.env.local"

echo "Supabase configuration added to frontend/.env.local"
echo ""
echo "Please replace 'your_supabase_url' and 'your_supabase_anon_key' with your actual Supabase credentials."
echo ""
echo "Instructions:"
echo "1. Go to your Supabase project dashboard"
echo "2. Navigate to Settings > API"
echo "3. Copy the 'Project URL' as NEXT_PUBLIC_SUPABASE_URL"
echo "4. Copy the 'Anonymous Key' as NEXT_PUBLIC_SUPABASE_ANON_KEY"