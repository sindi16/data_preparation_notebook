import "./Skills.css";

export default function Skills() {
  return (
    <section id="skills" className="skills-section">

      <h2>Skills</h2>
      <p className="skills-subtitle">
        Technologies and concepts I work with in Data Science and Machine Learning
      </p>

      <div className="skills-grid">

        <div className="skill-card">
          <h3>Programming</h3>
          <p>Python • JavaScript • SQL • C</p>
        </div>

        <div className="skill-card">
          <h3>Machine Learning</h3>
          <p>Regression • Classification • Clustering • Scikit-learn</p>
        </div>

        <div className="skill-card">
          <h3>Deep Learning</h3>
          <p>TensorFlow • PyTorch • CNN • Neural Networks</p>
        </div>

        <div className="skill-card">
          <h3>Data Science</h3>
          <p>Pandas • NumPy • Data Cleaning • Visualization</p>
        </div>

        <div className="skill-card">
          <h3>Computer Vision</h3>
          <p>Image Classification • Object Detection</p>
        </div>

        <div className="skill-card">
          <h3>NLP</h3>
          <p>Tokenization • TF-IDF • Word Embeddings • RNN</p>
        </div>

        <div className="skill-card">
          <h3>Tools</h3>
          <p>Git • GitHub • Linux • Jupyter Notebook</p>
        </div>

      </div>

    </section>
  );
}