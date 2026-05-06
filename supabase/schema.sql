-- Pareto Form -> Slack Notification PoC
-- Run this in the Supabase SQL editor to create the 3 tables and RLS policies.

-- customers: AI companies requesting early access
CREATE TABLE customers (
    id                uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    created_at        timestamptz NOT NULL DEFAULT now(),
    name              text NOT NULL,
    work_email        text NOT NULL,
    company           text NOT NULL,
    role              text NOT NULL,
    company_size      text NOT NULL,
    biggest_challenge text
);

-- experts: expert network applicants
CREATE TABLE experts (
    id                   uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    created_at           timestamptz NOT NULL DEFAULT now(),
    full_name            text NOT NULL,
    work_email           text NOT NULL,
    current_role_company text NOT NULL,
    area_of_expertise    text NOT NULL,
    years_of_experience  text NOT NULL,
    linkedin_url         text
);

-- participants: research study participants
CREATE TABLE participants (
    id         uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    created_at timestamptz NOT NULL DEFAULT now(),
    full_name  text NOT NULL,
    email      text NOT NULL,
    occupation text NOT NULL,
    ai_usage   text NOT NULL,
    topics     text
);

-- Enable RLS and allow anon inserts (PoC only, change in prod)
ALTER TABLE customers ENABLE ROW LEVEL SECURITY;
ALTER TABLE experts ENABLE ROW LEVEL SECURITY;
ALTER TABLE participants ENABLE ROW LEVEL SECURITY;

CREATE POLICY "anon insert customers"    ON customers    FOR INSERT TO anon WITH CHECK (true);
CREATE POLICY "anon insert experts"      ON experts      FOR INSERT TO anon WITH CHECK (true);
CREATE POLICY "anon insert participants" ON participants FOR INSERT TO anon WITH CHECK (true);
