import "./Contact.css";

function Contact() {
  return (
    <section id="contact" className="contact-section">

      <h2>Contact Me</h2>

      <p className="contact-description">
        I am open to opportunities in Machine Learning, Data Science, and AI.
        Feel free to reach out for collaborations, internships, or projects.
      </p>

      <div className="contact-grid">

        <div className="contact-card">
          <h3>Email</h3>
          <a href="mailto:sindibardhi078@gmail.com">
            sindibardhi078@gmail.com
          </a>
        </div>

        <div className="contact-card">
          <h3>Phone</h3>
          <p>+355 68 363 6243</p>
        </div>

        <div className="contact-card">
          <h3>GitHub</h3>
          <a href="https://github.com/sindi16" target="_blank" rel="noreferrer">
            github.com/sindi16
          </a>
        </div>

        <div className="contact-card">
          <h3>LinkedIn</h3>
          <a href="https://linkedin.com/in/sindibardhi" target="_blank" rel="noreferrer">
            linkedin.com/in/sindibardhi
          </a>
        </div>

      </div>

    </section>
  );
}

export default Contact;