# ADR-0001: Postgres stores the data, Redis reads the session

## Status

Accepted. Describes the stores the app already uses.

## Context

The app started on a SQLite file. On Render the filesystem does not keep that file. Every guest and staff request reads a session: the table code, who may order, and the staff sign-in.

## Decision

PostgreSQL is the database. Django reads it from `DATABASE_URL`. On Render that URL uses SSL.

Redis is the session cache. Django reads it from `REDIS_URL`. The session row is still written to PostgreSQL, so a Redis restart does not drop a table or a staff sign-in.

Both variables are required. A missing one stops the process.

## Consequences

Do not add a SQLite path back. Do not put sessions only in Redis. A different database or a different session store is a new ADR.
