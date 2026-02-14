-- Enable UUID extension
create extension if not exists "uuid-ossp";

-- USERS TABLE (Handled mostly by Supabase Auth, but usually we need a public profile table)
create table public.users (
  id uuid references auth.users not null primary key,
  email text,
  full_name text,
  role text check (role in ('student', 'owner')),
  phone_number text,
  created_at timestamp with time zone default timezone('utc'::text, now()) not null
);

-- Enable RLS
alter table public.users enable row level security;

-- Policies for Users
create policy "Public profiles are viewable by everyone."
  on users for select
  using ( true );

create policy "Users can insert their own profile."
  on users for insert
  with check ( auth.uid() = id );

create policy "Users can update own profile."
  on users for update
  using ( auth.uid() = id );

-- LISTINGS TABLE
create table public.listings (
  id uuid default uuid_generate_v4() primary key,
  owner_id uuid references public.users(id) not null,
  title text not null,
  description text,
  address text not null,
  latitude float, -- For proximity calculation
  longitude float,
  price_rent numeric not null,
  price_deposit numeric not null,
  gender_pref text check (gender_pref in ('male', 'female', 'any')),
  room_sharing_type text check (room_sharing_type in ('single', 'double', 'triple', 'dorm')),
  food_included boolean default false,
  images text[], -- Array of image URLs
  created_at timestamp with time zone default timezone('utc'::text, now()) not null
);

-- Enable RLS
alter table public.listings enable row level security;

-- Policies for Listings
create policy "Listings are viewable by everyone."
  on listings for select
  using ( true );

create policy "Owners can insert their own listings."
  on listings for insert
  with check ( auth.uid() = owner_id ); -- simplified check, ideally check user role too

create policy "Owners can update their own listings."
  on listings for update
  using ( auth.uid() = owner_id );

-- AMENITIES TABLE (One-to-One with Listings for simplicity in this MVP)
create table public.amenities (
  id uuid default uuid_generate_v4() primary key,
  listing_id uuid references public.listings(id) on delete cascade not null,
  wifi boolean default false,
  ac boolean default false,
  laundry boolean default false,
  cctv boolean default false,
  power_backup boolean default false,
  housekeeping boolean default false,
  gym boolean default false
);

-- RLS for Amenities
alter table public.amenities enable row level security;
create policy "Amenities viewable by everyone" on amenities for select using (true);
create policy "Owners can insert amenities" on amenities for insert with check (
  exists ( select 1 from listings where id = listing_id and owner_id = auth.uid() )
);

-- BOOKINGS TABLE
create table public.bookings (
  id uuid default uuid_generate_v4() primary key,
  listing_id uuid references public.listings(id) not null,
  student_id uuid references public.users(id) not null,
  status text check (status in ('pending', 'confirmed', 'rejected')) default 'pending',
  message text,
  created_at timestamp with time zone default timezone('utc'::text, now()) not null
);

-- RLS for Bookings
alter table public.bookings enable row level security;

create policy "Students can view their own bookings"
  on bookings for select
  using ( auth.uid() = student_id );

create policy "Owners can view bookings for their listings"
  on bookings for select
  using ( 
    exists ( select 1 from listings where id = listing_id and owner_id = auth.uid() )
  );

create policy "Students can create bookings"
  on bookings for insert
  with check ( auth.uid() = student_id );
