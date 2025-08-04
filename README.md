# Azure Billing Cost Optimization

This repo contains a solution to archive old billing records from Azure Cosmos DB to Blob Storage while maintaining API contract and no downtime.

## Problem Statement
- Our Azure serverless architecture uses Cosmos DB for all billing records.
- Database growth (2M+, up to 300KB/record) led to high costs.
- Old records (>3 months) are rarely accessed, but must remain available.
- Key constraints: zero downtime, no API contract changes, simplicity.

## Solution Overview
- **Active Data** (≤3 months): Stay in Cosmos DB for fast access.
- **Archived Data** (>3 months): Moved to Azure Blob Storage for low cost.
- **Unified Data Access**: Seamless application layer ensures API is untouched—old records are fetched from Blob if not found in Cosmos.

## Key Benefits
- **Massive cost reduction**: Cosmos DB usage and RUs plummet after archiving.
- **No downtime, no data loss:** Migration and access layer upgrades are background and atomic.
- **Zero API disruption:** Clients experience no change, satisfying one of the hardest requirements.

## Architecture Diagram
