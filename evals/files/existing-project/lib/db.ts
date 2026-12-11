import { Pool } from "pg";

const pool = new Pool({ connectionString: process.env.DATABASE_URL });

export function query(text: string) {
  return pool.query(text);
}
