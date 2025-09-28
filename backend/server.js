const express = require("express");
const cors = require("cors");
require("dotenv").config();

const app = express();

// Middleware
app.use(cors());
app.use(express.json());

// Health Check
app.get("/api/health", (req, res) => {
    res.json({ 
        status: "OK", 
        message: "BankEase Backend Server is running!",
        timestamp: new Date().toISOString(),
        version: "1.0.0"
    });
});

// ==================== AUTHENTICATION ENDPOINTS ====================
app.post("/api/auth/register", (req, res) => {
    res.json({
        success: true,
        message: "Bank registered successfully",
        data: {
            bankId: "BANK001",
            name: req.body.bankName || "Test Bank",
            email: req.body.email,
            status: "active"
        }
    });
});

app.post("/api/auth/login", (req, res) => {
    const { employeeId, password } = req.body;
    
    // Mock authentication
    if (employeeId && password) {
        res.json({
            success: true,
            message: "Login successful",
            data: {
                token: "mock_jwt_token_here",
                user: {
                    id: "1",
                    employeeId: employeeId,
                    name: "John Doe",
                    email: "john.doe@bankease.com",
                    team: "customer-support",
                    role: "agent"
                }
            }
        });
    } else {
        res.status(401).json({
            success: false,
            message: "Invalid credentials"
        });
    }
});

app.get("/api/auth/me", (req, res) => {
    // Mock current user data
    res.json({
        success: true,
        data: {
            id: "1",
            employeeId: "EMP001",
            name: "John Doe",
            email: "john.doe@bankease.com",
            team: "customer-support",
            role: "agent",
            bank: "BankEase Main Branch"
        }
    });
});

// ==================== COMPLAINTS ENDPOINTS ====================
let mockComplaints = [
    {
        id: "COMP001",
        date: "2024-01-15T10:30:00Z",
        customerName: "Alice Johnson",
        customerEmail: "alice@email.com",
        customerPhone: "+1234567890",
        description: "Unauthorized transaction on my savings account",
        priority: "high",
        status: "open",
        product: "Savings Account",
        category: "fraud",
        assignedTo: "EMP001",
        createdAt: new Date().toISOString()
    },
    {
        id: "COMP002",
        date: "2024-01-14T14:20:00Z",
        customerName: "Bob Smith",
        customerEmail: "bob@email.com",
        customerPhone: "+1234567891",
        description: "Online banking access issue",
        priority: "medium",
        status: "in-progress",
        product: "Digital Banking",
        category: "technical",
        assignedTo: "EMP002",
        createdAt: new Date().toISOString()
    }
];

// GET all complaints (with filtering)
app.get("/api/complaints", (req, res) => {
    const { status, priority, category } = req.query;
    let filteredComplaints = [...mockComplaints];

    if (status) {
        filteredComplaints = filteredComplaints.filter(c => c.status === status);
    }
    if (priority) {
        filteredComplaints = filteredComplaints.filter(c => c.priority === priority);
    }
    if (category) {
        filteredComplaints = filteredComplaints.filter(c => c.category === category);
    }

    res.json({
        success: true,
        data: filteredComplaints,
        total: filteredComplaints.length
    });
});

// GET single complaint
app.get("/api/complaints/:id", (req, res) => {
    const complaint = mockComplaints.find(c => c.id === req.params.id);
    if (complaint) {
        res.json({ success: true, data: complaint });
    } else {
        res.status(404).json({ success: false, message: "Complaint not found" });
    }
});

// POST new complaint
app.post("/api/complaints", (req, res) => {
    const newComplaint = {
        id: `COMP${String(mockComplaints.length + 1).padStart(3, '0')}`,
        ...req.body,
        status: "open",
        createdAt: new Date().toISOString()
    };
    mockComplaints.push(newComplaint);
    res.json({ success: true, data: newComplaint });
});

// UPDATE complaint
app.put("/api/complaints/:id", (req, res) => {
    const index = mockComplaints.findIndex(c => c.id === req.params.id);
    if (index !== -1) {
        mockComplaints[index] = { ...mockComplaints[index], ...req.body };
        res.json({ success: true, data: mockComplaints[index] });
    } else {
        res.status(404).json({ success: false, message: "Complaint not found" });
    }
});

// AI Classification
app.post("/api/complaints/ai-classify", (req, res) => {
    const { description } = req.body;
    
    // Mock AI classification
    const categories = ["technical", "fraud", "billing", "service", "general"];
    const priorities = ["low", "medium", "high"];
    
    res.json({
        success: true,
        data: {
            suggestedCategory: categories[Math.floor(Math.random() * categories.length)],
            suggestedPriority: priorities[Math.floor(Math.random() * priorities.length)],
            confidence: (Math.random() * 0.5 + 0.5).toFixed(2) // 0.5 to 1.0
        }
    });
});

// ==================== TEAMS ENDPOINTS ====================
const mockTeams = [
    {
        id: "TEAM001",
        name: "Customer Support",
        lead: "Sarah Johnson",
        members: ["EMP001", "EMP002", "EMP003"],
        activeComplaints: 12,
        performance: 94.5
    },
    {
        id: "TEAM002", 
        name: "Fraud Detection",
        lead: "Mike Chen",
        members: ["EMP004", "EMP005"],
        activeComplaints: 5,
        performance: 98.2
    }
];

app.get("/api/teams", (req, res) => {
    res.json({ success: true, data: mockTeams });
});

app.get("/api/teams/:id", (req, res) => {
    const team = mockTeams.find(t => t.id === req.params.id);
    if (team) {
        res.json({ success: true, data: team });
    } else {
        res.status(404).json({ success: false, message: "Team not found" });
    }
});

app.put("/api/teams/:id", (req, res) => {
    const index = mockTeams.findIndex(t => t.id === req.params.id);
    if (index !== -1) {
        mockTeams[index] = { ...mockTeams[index], ...req.body };
        res.json({ success: true, data: mockTeams[index] });
    } else {
        res.status(404).json({ success: false, message: "Team not found" });
    }
});

// ==================== ANALYTICS ENDPOINTS ====================
app.get("/api/analytics/dashboard", (req, res) => {
    res.json({
        success: true,
        data: {
            totalComplaints: mockComplaints.length,
            openComplaints: mockComplaints.filter(c => c.status === 'open').length,
            resolvedToday: Math.floor(Math.random() * 10),
            averageResolutionTime: "2.5 hours",
            customerSatisfaction: 92.5
        }
    });
});

app.get("/api/analytics/complaints-trend", (req, res) => {
    res.json({
        success: true,
        data: {
            labels: ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
            values: [45, 52, 48, 55, 60, 58]
        }
    });
});

app.get("/api/analytics/team-performance", (req, res) => {
    res.json({
        success: true,
        data: mockTeams.map(team => ({
            team: team.name,
            performance: team.performance,
            resolved: Math.floor(Math.random() * 50) + 20
        }))
    });
});

// Start server
const PORT = process.env.PORT || 5000;
app.listen(PORT, () => {
    console.log("🚀 BankEase Backend Server Started Successfully!");
    console.log(`📍 Server running on: http://localhost:${PORT}`);
    console.log(`📊 Health check: http://localhost:${PORT}/api/health`);
    console.log("📋 Available APIs:");
    console.log("   🔐 Authentication: /api/auth/*");
    console.log("   📝 Complaints: /api/complaints/*"); 
    console.log("   👥 Teams: /api/teams/*");
    console.log("   📈 Analytics: /api/analytics/*");
    console.log("⏰ Server started at:", new Date().toLocaleString());
});