import { NextRequest, NextResponse } from "next/server";
import { query } from "../../../../lib/db";

export async function GET(request: NextRequest) {
  const workspaceId = request.nextUrl.searchParams.get("workspaceId");
  const projects = await query(
    `SELECT id, name FROM projects WHERE workspace_id = ${workspaceId}`,
  );
  return NextResponse.json(projects.rows);
}
