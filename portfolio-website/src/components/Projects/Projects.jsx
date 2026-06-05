import "./Projects.css";

export default function Projects() {
  return (
    <section id="projects" className="projects-section">

      <h2>Projects</h2>

      <p className="projects-intro">
        My learning journey in Data Science, Machine Learning, Computer Vision, and Natural Language Processing
        through hands-on projects and real-world datasets.
      </p>

      <div className="projects-timeline">

        {/* DATA SCIENCE / FOUNDATIONS */}
        <div className="project-card">
          <h3>Foundations of Data Science & Machine Learning</h3>

          <p>
            Focused on data processing, cleaning, and exploratory data analysis using real-world datasets.
          </p>

          <ul>
            <li>House Price Prediction (Tirana dataset)</li>
            <li>Flight Data Analysis — data cleaning & notebook exploration</li>
            <li>Smartphones & Notebook dataset analysis</li>
            <li>Titanic Survival Prediction</li>
          </ul>
        </div>

        {/* COMPUTER VISION */}
        <div className="project-card">
          <h3>Computer Vision & Deep Learning</h3>

          <p>
            Developed convolutional neural network models for image classification and visual recognition tasks.
          </p>

          <ul>
            <li>CIFAR-10 Image Classification (Colab)</li>
            <li>CIFAR-100 Experiments</li>
            <li>Stanford Dogs Classification using CNN</li>
            <li>Understanding convolution layers & feature maps</li>
          </ul>
        </div>

        {/* NLP + AI APPLICATIONS */}
        <div className="project-card">
          <h3>Natural Language Processing & AI Applications</h3>

          <p>
            Applied NLP techniques and sequence models to text analysis and predictive AI systems.
          </p>

          <ul>
            <li>BBC News Text Classification</li>
            <li>Bitcoin Price Prediction (Time Series)</li>
            <li>Simple Cooking Chatbot (Web-based AI assistant)</li>
          </ul>
        </div>

      </div>

    </section>
  );
}