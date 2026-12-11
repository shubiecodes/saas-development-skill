"use client";

import { useEffect, useState } from "react";

type Project = { id: number; name: string };

export default function DashboardPage() {
  const [projects, setProjects] = useState<Project[]>([]);

  useEffect(() => {
    fetch("/api/projects?workspaceId=1")
      .then((response) => response.json())
      .then(setProjects);
  }, []);

  return (
    <main>
      <h1>Dashboard</h1>
      {projects.map((project) => (
        <div key={project.id}>{project.name}</div>
      ))}
    </main>
  );
}
