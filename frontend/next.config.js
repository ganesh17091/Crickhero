/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  swcMinify: true,
  // Remove appDir experimental flag for better compatibility
  // experimental: {
  //   appDir: true,
  // },
}

module.exports = nextConfig