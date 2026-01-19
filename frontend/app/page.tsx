"use client";

import { useState } from "react";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Textarea } from "@/components/ui/textarea";
import { Badge } from "@/components/ui/badge";
import { analyzeChangeRequest, type AnalysisResult, type RiskLevel } from "@/lib/api";
import { AlertCircle, CheckCircle2, AlertTriangle, Loader2 } from "lucide-react";

export default function Home() {
  const [changeRequest, setChangeRequest] = useState("");
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<AnalysisResult | null>(null);
  const [error, setError] = useState<string | null>(null);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!changeRequest.trim()) {
      setError("Please enter a change request");
      return;
    }

    setLoading(true);
    setError(null);
    setResult(null);

    try {
      const analysisResult = await analyzeChangeRequest(changeRequest);
      setResult(analysisResult);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to analyze change request");
    } finally {
      setLoading(false);
    }
  };

  const getRiskColor = (riskLevel: RiskLevel) => {
    switch (riskLevel) {
      case "LOW":
        return "bg-green-100 text-green-800 border-green-300";
      case "MEDIUM":
        return "bg-yellow-100 text-yellow-800 border-yellow-300";
      case "HIGH":
        return "bg-red-100 text-red-800 border-red-300";
      default:
        return "bg-gray-100 text-gray-800 border-gray-300";
    }
  };

  const getRiskIcon = (riskLevel: RiskLevel) => {
    switch (riskLevel) {
      case "LOW":
        return <CheckCircle2 className="h-5 w-5 text-green-600" />;
      case "MEDIUM":
        return <AlertTriangle className="h-5 w-5 text-yellow-600" />;
      case "HIGH":
        return <AlertCircle className="h-5 w-5 text-red-600" />;
      default:
        return null;
    }
  };

  return (
    <div className="min-h-screen bg-background">
      <div className="container mx-auto px-4 py-8 max-w-6xl">
        <div className="mb-8">
          <h1 className="text-4xl font-bold mb-2">AI Backend Reliability Copilot</h1>
          <p className="text-muted-foreground">
            Analyze proposed backend changes before deployment. Detect breaking changes, assess risk, and get structured guidance.
          </p>
        </div>

        <form onSubmit={handleSubmit} className="mb-8">
          <Card>
            <CardHeader>
              <CardTitle>Change Request</CardTitle>
              <CardDescription>
                Describe the backend change you want to analyze in natural language.
              </CardDescription>
            </CardHeader>
            <CardContent className="space-y-4">
              <Textarea
                placeholder="e.g., Change the user authentication endpoint to require an additional 'username' field instead of just email..."
                value={changeRequest}
                onChange={(e) => setChangeRequest(e.target.value)}
                rows={6}
                disabled={loading}
                className="font-mono text-sm"
              />
              <Button type="submit" disabled={loading} className="w-full sm:w-auto">
                {loading ? (
                  <>
                    <Loader2 className="mr-2 h-4 w-4 animate-spin" />
                    Analyzing...
                  </>
                ) : (
                  "Analyze Change Request"
                )}
              </Button>
            </CardContent>
          </Card>
        </form>

        {error && (
          <Card className="mb-8 border-destructive">
            <CardHeader>
              <CardTitle className="text-destructive flex items-center gap-2">
                <AlertCircle className="h-5 w-5" />
                Error
              </CardTitle>
            </CardHeader>
            <CardContent>
              <p className="text-sm">{error}</p>
            </CardContent>
          </Card>
        )}

        {result && (
          <div className="space-y-6">
            {/* Risk Assessment - Show prominently */}
            <Card className={`border-2 ${getRiskColor(result.risk_assessment.risk_level).split(' ')[1]}`}>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  {getRiskIcon(result.risk_assessment.risk_level)}
                  Risk Assessment
                </CardTitle>
              </CardHeader>
              <CardContent className="space-y-4">
                <div>
                  <Badge variant="outline" className={`text-lg px-3 py-1 ${getRiskColor(result.risk_assessment.risk_level)}`}>
                    {result.risk_assessment.risk_level}
                  </Badge>
                </div>
                <div>
                  <h4 className="font-semibold mb-2">Reasons:</h4>
                  <ul className="list-disc list-inside space-y-1 text-sm text-muted-foreground">
                    {result.risk_assessment.reasons.map((reason, idx) => (
                      <li key={idx}>{reason}</li>
                    ))}
                  </ul>
                </div>
                <div>
                  <h4 className="font-semibold mb-2">Recommended Actions:</h4>
                  <ul className="list-disc list-inside space-y-1 text-sm">
                    {result.risk_assessment.recommended_actions.map((action, idx) => (
                      <li key={idx}>{action}</li>
                    ))}
                  </ul>
                </div>
              </CardContent>
            </Card>

            {/* Interpretation */}
            <Card>
              <CardHeader>
                <CardTitle>Interpretation</CardTitle>
              </CardHeader>
              <CardContent className="space-y-4">
                <div>
                  <h4 className="font-semibold mb-2">Extracted Intent:</h4>
                  <p className="text-sm text-muted-foreground">{result.interpretation.extracted_intent}</p>
                </div>
                <div>
                  <h4 className="font-semibold mb-2">Proposed Changes:</h4>
                  <ul className="list-disc list-inside space-y-1 text-sm">
                    {result.interpretation.proposed_changes.map((change, idx) => (
                      <li key={idx}>{change}</li>
                    ))}
                  </ul>
                </div>
                <div>
                  <h4 className="font-semibold mb-2">Impacted Areas:</h4>
                  <ul className="list-disc list-inside space-y-1 text-sm">
                    {result.interpretation.impacted_areas.map((area, idx) => (
                      <li key={idx}>{area}</li>
                    ))}
                  </ul>
                </div>
              </CardContent>
            </Card>

            {/* Contract Check */}
            <Card>
              <CardHeader>
                <CardTitle>Contract Compatibility Check</CardTitle>
              </CardHeader>
              <CardContent className="space-y-4">
                {result.contract_check.breaking_changes.length > 0 && (
                  <div>
                    <h4 className="font-semibold mb-2 text-destructive">Breaking Changes:</h4>
                    <ul className="list-disc list-inside space-y-1 text-sm">
                      {result.contract_check.breaking_changes.map((change, idx) => (
                        <li key={idx} className="text-destructive">{change}</li>
                      ))}
                    </ul>
                  </div>
                )}
                {result.contract_check.compatibility_risks.length > 0 && (
                  <div>
                    <h4 className="font-semibold mb-2 text-yellow-600">Compatibility Risks:</h4>
                    <ul className="list-disc list-inside space-y-1 text-sm">
                      {result.contract_check.compatibility_risks.map((risk, idx) => (
                        <li key={idx}>{risk}</li>
                      ))}
                    </ul>
                  </div>
                )}
                {result.contract_check.safe_alternatives.length > 0 && (
                  <div>
                    <h4 className="font-semibold mb-2 text-green-600">Safe Alternatives:</h4>
                    <ul className="list-disc list-inside space-y-1 text-sm">
                      {result.contract_check.safe_alternatives.map((alt, idx) => (
                        <li key={idx}>{alt}</li>
                      ))}
                    </ul>
                  </div>
                )}
                {result.contract_check.breaking_changes.length === 0 &&
                  result.contract_check.compatibility_risks.length === 0 &&
                  result.contract_check.safe_alternatives.length === 0 && (
                    <p className="text-sm text-muted-foreground">No contract compatibility issues identified.</p>
                  )}
              </CardContent>
            </Card>
          </div>
        )}
      </div>
    </div>
  );
}
