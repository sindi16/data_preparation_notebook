import "./Hero.css";

export default function Hero() {
  return (
    <section id="home" className="hero-section">

      <div className="hero-container">

        {/* LEFT SIDE */}
        <div className="hero-text">
          <h1>
            Hi, I'm <span>Sindi Bardhi</span>
          </h1>

          <h2>Data & Machine Learning Specialist</h2>

          <p>
            I build intelligent systems using Machine Learning, Deep Learning,
            and Data Science to solve real-world problems.
          </p>

          <div className="hero-buttons">
            <a href="#projects" className="btn-primary">View Projects</a>
            <a href="#contact" className="btn-secondary">Contact Me</a>
          </div>
        </div>

        {/* RIGHT SIDE (VISUAL CARD) */}
        <div className="hero-card">
          <div className="card-glow"></div>

          <div className="card-content">
            <h3>AI Engineer</h3>
            <p>Machine Learning • Data Science • Deep Learning</p>

            <div className="tags">
              <span>Python</span>
              <span>TensorFlow</span>
              <span>PyTorch</span>
              <span>Scikit-learn</span>
            </div>
          </div>
        </div>

      </div>

    </section>
  );
}