export type BackendErrorShape = {
  error: {
    code: string;
    message: string;
  };
};

export class AppError extends Error {
  readonly code: string;
  readonly status: number;

  constructor(code: string, message: string, status: number) {
    super(message);
    this.name = 'AppError';
    this.code = code;
    this.status = status;
  }

  static isAppError(err: unknown): err is AppError {
    return err instanceof AppError;
  }
}

export function mapBackendError(body: BackendErrorShape, status: number): AppError {
  return new AppError(body.error.code, body.error.message, status);
}
