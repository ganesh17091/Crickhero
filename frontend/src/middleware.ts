import { NextRequest, NextFetchEvent } from 'next/server';
import { NextResponse } from 'next/server';

export function middleware(request: NextRequest, event: NextFetchEvent) {
  const path = request.nextUrl.pathname;

  // Define public routes that don't require authentication
  const publicRoutes = ['/auth/login', '/404'];

  // Check if the current path is a public route
  const isPublicRoute = publicRoutes.includes(path);

  // Check if user has a token (is authenticated)
  const token = request.cookies.get('token');

  // If user tries to access a protected route without being authenticated
  if (!isPublicRoute && !token) {
    return NextResponse.redirect(new URL('/auth/login', request.url));
  }

  // If user is authenticated and tries to access login page, redirect to dashboard
  if (isPublicRoute && token && path === '/auth/login') {
    return NextResponse.redirect(new URL('/dashboard', request.url));
  }

  return NextResponse.next();
}

export const config = {
  matcher: [
    '/((?!api|_next/static|_next/image|favicon.ico).*)',
  ],
};