from .interceptor import install_hook

# Run automatically the moment someone imports this package
install_hook()
__all__ = ["install_hook"]  # Exposes install_hook cleanly if needed
