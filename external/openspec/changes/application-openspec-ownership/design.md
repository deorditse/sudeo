# Design

This store owns external collection boundaries only. Frontend remains under its own store; the bot remains under external/tg_admin/openspec. Paired layout: [frontend change](../../../../frontend/openspec/changes/split-frontend-backend/proposal.md). Do not duplicate child behavior. Separate structural validation from executable implementation and live rollout.
