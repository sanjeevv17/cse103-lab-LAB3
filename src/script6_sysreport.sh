#!/bin/bash
# script6_sysreport.sh - Automated System Information Report (CSE103 Lab)

echo "=========================================="
echo "  SYSTEM REPORT - $(date)"
echo "=========================================="
echo "Hostname : $(hostname)"
echo "Uptime   : $(uptime -p 2>/dev/null || uptime)"
echo ""
echo "--- CPU Info ---"
grep -m 1 "model name" /proc/cpuinfo 2>/dev/null || uname -p
echo ""
echo "--- Memory Usage ---"
free -h 2>/dev/null || echo "Memory check unavailable on this host"
echo ""
echo "--- Disk Usage ---"
df -h / 2>/dev/null || df -h
echo ""
echo "--- Top 5 Processes by CPU ---"
ps aux --sort=-%cpu 2>/dev/null | head -n 6 || ps
echo "=========================================="
