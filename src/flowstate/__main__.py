"""Entry point for Flowstate application."""

from flowstate.app import FlowstateApp


def main() -> None:
    """Run the Flowstate application."""
    app = FlowstateApp()
    app.run()


if __name__ == "__main__":
    main()
