# Added in this build

- Persistent login saved in `localStorage` until Logout.
- 365-day access token with automatic renewal for active users.
- Direct messages stored in the database.
- Conversation list, user search, unread message count, message deletion, and live polling.
- Message links in the navigation, profiles, search results, and posts.
- Public comment threads shown directly under feed posts.
- Inline add/delete comment controls.
- “Liked by” list showing the users who liked each post.
- Notifications for likes, comments, follows, and messages.
- Separate unread badges for messages and notifications.

## Important deployment setting

Keep `SECRET_KEY` unchanged. Set `DATABASE_URL` to Supabase PostgreSQL or another PostgreSQL database so all data survives server restarts.

## Visible Messages Button Fix
- Added a permanent floating **Messages** button on logged-in pages.
- Highlighted Messages in the dashboard navigation.
- Added `/message`, `/message-page`, and `/messages-page` aliases.
- Added a prominent **Open Messages** button on the feed.
