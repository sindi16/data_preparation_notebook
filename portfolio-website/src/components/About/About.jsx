import "./About.css";

export default function About() {
  return (
    <section id="about" className="about-section">
      <div className="about-container">

        {/* LEFT SIDE */}
        <div className="about-card">
          <h2>About Me</h2>

          <p>
            I am a Data & Machine Learning Specialist focused on building AI systems,
            analyzing data, and solving real-world problems using modern machine learning techniques.
          </p>

          <p>
            I enjoy transforming data into insights and developing intelligent solutions
            using Python, Deep Learning, and Data Science tools.
          </p>

          <p>
            My goal is to grow as an AI engineer and contribute to impactful real-world AI systems.
          </p>
        </div>

        {/* RIGHT SIDE (SUMMARY STYLE) */}
        <div className="about-info">

          <h3>Technical Summary</h3>

          <div className="summary-card">
            <h4>Machine Learning</h4>
            <p>Supervised • Unsupervised • Regression • Classification</p>
          </div>

          <div className="summary-card">
            <h4>Deep Learning</h4>
            <p>CNNs • Neural Networks • Object Detection</p>
          </div>

          <div className="summary-card">
            <h4>Data Science</h4>
            <p>Data Cleaning • Feature Engineering • Visualization</p>
          </div>

          <div className="summary-card">
            <h4>NLP & Sequence Models</h4>
            <p>RNN • LSTM • GRU • TF-IDF • Word Embeddings</p>
          </div>

        </div>

      </div>
    </section>
  );
}