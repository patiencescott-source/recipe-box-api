
# Security baseline – Open API
Date: 2026-12-29

- Anonymous GET /recipes → 200 OK, returns all recipes, including one with "is_public": false ("Secret family hot sauce").
- Anonymous PATCH /recipes/2 → 200 OK, updates recipe 2 title to "Overnight oats — HACKED".
- Anonymous DELETE /recipes/<id-you-deleted> → 204 No Content, recipe is removed from GET /recipes results.
