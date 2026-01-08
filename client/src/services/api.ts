// Re-export API surface from lib/api

import * as lib from "@/lib/api";

// Preserve existing api object shape
export const api = {
  uploadCSV: lib.uploadCSV,
  getMetrics: lib.getMetrics,
  getTransactionsByHour: lib.getTransactionsByHour,
  getAnomaliesByHour: lib.getAnomaliesByHour,
  getRiskDistribution: lib.getRiskDistribution,
  getAnomalyReasons: lib.getAnomalyReasons,
  getFlaggedTransactions: lib.getFlaggedTransactions,
  getSimulationSummary: lib.getSimulationSummary,
  getSimulationSessions: lib.getSimulationSessions,
};

// Optional named exports
export const {
  uploadCSV,
  getMetrics,
  getTransactionsByHour,
  getAnomaliesByHour,
  getRiskDistribution,
  getAnomalyReasons,
  getFlaggedTransactions,
  getSimulationSummary,
  getSimulationSessions,
} = lib;
