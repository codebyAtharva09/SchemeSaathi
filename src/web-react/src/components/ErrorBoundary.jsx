import { Component } from "react";

export default class ErrorBoundary extends Component {
  state = { failed: false };
  static getDerivedStateFromError() { return { failed: true }; }
  componentDidCatch(e) { console.error("Scheme Saathi UI error:", e); }
  render() {
    if (!this.state.failed) return this.props.children;
    return (
      <div role="alert" style={{ maxWidth: 560, margin: "4rem auto", padding: "1.5rem", font: "17px/1.6 system-ui, sans-serif" }}>
        <h1 style={{ fontSize: 22 }}>Something went wrong. कुछ गड़बड़ हो गई।</h1>
        <p>Please reload the page. Nothing you typed was saved or sent anywhere.</p>
        <button onClick={() => location.reload()} style={{ font: "inherit", padding: ".6rem 1.2rem" }}>Reload / फिर लोड करें</button>
      </div>
    );
  }
}
