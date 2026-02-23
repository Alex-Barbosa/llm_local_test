# llm-local-test

## Project Setup

This project uses PyTorch, which requires special installation steps for GPU (CUDA) support. Please follow the instructions below to ensure correct setup on your machine.

### 1. Python Version

- Requires Python >= 3.14

### 2. Install Dependencies

#### a. Install PyTorch with CUDA (GPU) Support

PyTorch provides CUDA-enabled wheels on a separate index. To install the correct version for your CUDA toolkit, use the following command (replace `cu131` with your CUDA version if different):

```
uv pip install torch torchvision torchaudio --extra-index-url https://download.pytorch.org/whl/cu131
```

- For other CUDA versions, see the official PyTorch install guide: https://pytorch.org/get-started/locally/
- If you do not have a compatible GPU, you can install the CPU-only version (no extra index URL needed):
  ```
  uv add torch torchvision torchaudio
  ```

#### b. Install Other Dependencies

All other dependencies are listed in `pyproject.toml`. To install them:

```
uv pip install
```

### 3. Additional Notes

- Always use the correct CUDA version for your system.
- If you update your CUDA toolkit, you may need to reinstall PyTorch with the matching wheel.
- If you use a different dependency manager (pip, poetry, etc.), adapt the install commands accordingly.

### 4. Example Usage

Add your usage instructions here.

---

For more details, see the official documentation for each library.
