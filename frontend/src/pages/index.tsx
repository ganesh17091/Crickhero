import type { NextPage } from 'next';
import Head from 'next/head';

const Home: NextPage = () => {
  return (
    <div className="min-h-screen bg-gray-50">
      <Head>
        <title>CrickHero - Cricket Management Platform</title>
        <meta name="description" content="Manage cricket teams, players, venues, tournaments and matches" />
      </Head>

      <main className="container mx-auto px-4 py-8">
        <h1 className="text-3xl font-bold text-center mb-8">Welcome to CrickHero</h1>
        <p className="text-center text-gray-600 mb-8">
          A comprehensive cricket management platform
        </p>
      </main>
    </div>
  );
};

export default Home;