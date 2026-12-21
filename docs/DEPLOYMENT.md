# Deployment Guide: Render PostgreSQL + Render + Vercel

## Folder Structure

```text
Defence-Project/
├── backend/         Spring Boot 3.5 (Java 25) + Dockerfile for Render
├── frontend/        Angular 14 SPA + vercel.json for Vercel
├── database/        Reference SQL schema & seed scripts
├── docs/            Documentation & deployment guide
├── render.yaml      Render Blueprint (PostgreSQL + Backend)
└── .env.example     Example environment variables
```

## Database & Roles (Automatic Setup)

You do **not** need to run any SQL scripts manually. When the backend starts against an empty PostgreSQL database:
1. Spring Boot runs `classpath:db/schema.sql` (`CREATE TABLE IF NOT EXISTS ...`) to create all 15 tables and 13 indexes.
2. `DatabaseSeeder` automatically creates:
   - Two roles: `ROLE_ADMIN` and `ROLE_USER`
   - Prepopulated Admin account: username `admin` (password from `APP_ADMIN_PASSWORD`, default `Admin@123`)
   - Demo User account: username `user` (password from `APP_USER_PASSWORD`, default `User@123`)
   - Lookup statuses and fictional sample records.
3. Once logged in as **admin**, open **Users (Admin)** in the sidebar (`/users`) to create new `ADMIN` or `USER` accounts.

---

## Step 1: Deploy PostgreSQL + Backend on Render

1. Push this repository to GitHub.
2. Go to [Render Dashboard](https://dashboard.render.com/) -> **New +** -> **Blueprint** (or create **PostgreSQL** + **Web Service** manually).
3. Select your GitHub repository; Render reads `render.yaml` and creates:
   - `j14-postgres` (managed PostgreSQL database)
   - `j14-backend` (Docker Spring Boot service)
4. Wait for `j14-backend` to deploy and copy its URL (e.g., `https://j14-backend.onrender.com`).
5. Verify `https://j14-backend.onrender.com/api/health` returns `{"status":"UP"}`.

*(Tip: Change `APP_ADMIN_PASSWORD` and `APP_USER_PASSWORD` in Render's Environment tab after first deploy.)*

---

## Step 2: Deploy Frontend on Vercel

1. In `frontend/vercel.json`, make sure the `/api/:path*` destination matches your Render backend URL:
   ```json
   {
     "rewrites": [
       { "source": "/api/:path*", "destination": "https://YOUR-RENDER-URL.onrender.com/api/:path*" },
       { "source": "/(.*)", "destination": "/index.html" }
     ]
   }
   ```
   *(Using Vercel rewrites keeps `/api/...` same-origin so session cookies and CSRF tokens work reliably across browsers.)*
2. Go to [Vercel Dashboard](https://vercel.com/) -> **Add New Project** -> Import your GitHub repository.
3. Set **Root Directory** to `frontend`.
4. Build settings (auto-detected for Angular):
   - **Build Command:** `npm run build`
   - **Output Directory:** `dist/defence-procurement-ui`
5. Click **Deploy**.
6. *(Optional)* In Render -> `j14-backend` -> **Environment**, add your Vercel URL to `APP_CORS_ALLOWED_ORIGIN` (e.g., `https://your-app.vercel.app`).
