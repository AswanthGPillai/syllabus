const courses = ["React", "API Integration", "Routing", "Project"];

export default function App() {
  return (
    <main>
      <h1>Modern Web Application Development with React</h1>
      <ul>
        {courses.map((course) => (
          <li key={course}>{course}</li>
        ))}
      </ul>
    </main>
  );
}

