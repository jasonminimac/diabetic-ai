-- Initialize TimescaleDB extension for time-series data
-- This script runs on PostgreSQL container startup

-- Create TimescaleDB extension
CREATE EXTENSION IF NOT EXISTS timescaledb CASCADE;

-- Grant permissions
GRANT USAGE ON SCHEMA timescaledb TO PUBLIC;
GRANT EXECUTE ON ALL FUNCTIONS IN SCHEMA timescaledb TO PUBLIC;

-- Log initialization
SELECT 'TimescaleDB extension initialized successfully' as status;
