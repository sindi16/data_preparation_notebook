import "./Education.css";

export default function Education() {
  return (
    <section id="education" className="education-section">

      <h2>Education</h2>

      <div className="education-container">

        {/* BUSINESS / ECONOMICS */}
        <div className="education-card">
          <h3>Economics & Business Informatics</h3>
          <p>
            Studied economics, business processes, information systems, and data management fundamentals.
          </p>
        </div>

        {/* HOLBERTON FOUNDATION */}
        <div className="education-card highlight">
          <h3>Holberton School — Foundation of Computer Science</h3>
          <p>
            Built a strong foundation in software engineering and problem-solving.
            Learned programming fundamentals in <b>C</b>, <b>Python</b>, and basic <b>JavaScript</b>.
          </p>
          <p>
            Gained experience with <b>databases (SQL)</b>, algorithms, data structures,
            and software development principles.
          </p>
        </div>

        {/* MACHINE LEARNING */}
        <div className="education-card">
          <h3>Machine Learning & Data Science Studies</h3>
          <p>
            Studying supervised and unsupervised learning, deep learning, computer vision,
            and natural language processing.
          </p>
        </div>

      </div>

    </section>
  );
}