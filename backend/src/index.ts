// src/index.ts - Diabetic AI Backend Entry Point
import express, { Express, Request, Response, NextFunction } from 'express';
import helmet from 'helmet';
import cors from 'cors';
import rateLimit from 'express-rate-limit';
import pino from 'pino';
import dotenv from 'dotenv';
import { PrismaClient } from '@prisma/client';
import { v4 as uuidv4 } from 'uuid';

// Load environment
dotenv.config();

// Initialize logger
const logger = pino(process.env.NODE_ENV === 'production' 
  ? {} 
  : { transport: { target: 'pino-pretty' } }
);

// Initialize Prisma
const prisma = new PrismaClient();

// Initialize Express
const app: Express = express();
const PORT = process.env.PORT || 3000;
const NODE_ENV = process.env.NODE_ENV || 'development';

// Middleware
app.use(helmet());
app.use(cors({
  origin: process.env.CORS_ORIGIN || ['http://localhost:3000', 'http://localhost:19006'],
  credentials: true,
}));
app.use(express.json({ limit: '10kb' }));

// Rate limiting
const limiter = rateLimit({
  windowMs: 15 * 60 * 1000, // 15 minutes
  max: 100, // limit each IP to 100 requests per windowMs
  message: 'Too many requests, please try again later',
});
app.use(limiter);

// Request logging middleware
app.use((req: Request, res: Response, next: NextFunction) => {
  const requestId = uuidv4();
  res.setHeader('X-Request-ID', requestId);
  
  const start = Date.now();
  res.on('finish', () => {
    const duration = Date.now() - start;
    logger.info({
      requestId,
      method: req.method,
      path: req.path,
      status: res.statusCode,
      duration,
    });
  });
  
  next();
});

// Health check endpoint
app.get('/health', (_req: Request, res: Response) => {
  res.json({ status: 'ok', timestamp: new Date().toISOString(), version: '0.1.0' });
});

// Version endpoint
app.get('/version', (_req: Request, res: Response) => {
  res.json({ version: '0.1.0', phase: 'MVP', releaseDate: '2026-06-18' });
});

// API v1 placeholder routes
const apiRouter = express.Router();

// Auth routes (TODO: implement in Week 2)
apiRouter.post('/auth/register', (_req: Request, res: Response) => {
  res.status(501).json({ error: 'Not implemented', message: 'Auth implementation coming in Week 2' });
});

apiRouter.post('/auth/login', (_req: Request, res: Response) => {
  res.status(501).json({ error: 'Not implemented', message: 'Auth implementation coming in Week 2' });
});

// CGM routes (TODO: implement in Week 2)
apiRouter.post('/cgm/authorize', (_req: Request, res: Response) => {
  res.status(501).json({ error: 'Not implemented', message: 'Dexcom OAuth coming in Week 2' });
});

apiRouter.get('/cgm/status', (_req: Request, res: Response) => {
  res.status(501).json({ error: 'Not implemented', message: 'CGM status endpoint coming in Week 2' });
});

// Glucose logging (TODO: implement in Week 2)
apiRouter.post('/glucose/log', (_req: Request, res: Response) => {
  res.status(501).json({ error: 'Not implemented', message: 'Glucose logging coming in Week 2' });
});

apiRouter.get('/glucose/history', (_req: Request, res: Response) => {
  res.status(501).json({ error: 'Not implemented', message: 'Glucose history endpoint coming in Week 2' });
});

// User profile routes (TODO: implement in Week 2)
apiRouter.get('/user/profile', (_req: Request, res: Response) => {
  res.status(501).json({ error: 'Not implemented', message: 'User profile endpoint coming in Week 2' });
});

apiRouter.put('/user/profile', (_req: Request, res: Response) => {
  res.status(501).json({ error: 'Not implemented', message: 'Profile update endpoint coming in Week 2' });
});

// Mount API routes
app.use('/api/v1', apiRouter);

// 404 handler
app.use((_req: Request, res: Response) => {
  res.status(404).json({ 
    error: 'Not Found', 
    message: 'The requested endpoint does not exist',
    version: '0.1.0'
  });
});

// Error handler
app.use((err: any, _req: Request, res: Response, _next: NextFunction) => {
  logger.error({ error: err, message: err.message });
  res.status(err.status || 500).json({ 
    error: 'Internal Server Error', 
    message: NODE_ENV === 'development' ? err.message : 'An error occurred'
  });
});

// Start server
const startServer = async () => {
  try {
    // Test database connection
    await prisma.$queryRaw`SELECT 1`;
    logger.info('Database connection successful');

    app.listen(PORT, () => {
      logger.info(`🚀 Server running on http://localhost:${PORT} [${NODE_ENV}]`);
      logger.info(`📚 API version: 0.1.0 | Phase: MVP | Database: PostgreSQL + TimescaleDB`);
    });
  } catch (error) {
    logger.error('Failed to start server:', error);
    process.exit(1);
  }
};

// Graceful shutdown
process.on('SIGTERM', async () => {
  logger.info('SIGTERM received, shutting down gracefully');
  await prisma.$disconnect();
  process.exit(0);
});

startServer();

export default app;
