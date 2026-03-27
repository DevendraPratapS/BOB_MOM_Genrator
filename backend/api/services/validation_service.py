from typing import Dict, List, Any
import re

class MoMValidator:
    """Validate generated MoM for quality and completeness"""
    
    def validate(self, mom_data: Dict) -> Dict[str, Any]:
        """
        Validate MoM data for quality and completeness
        
        Args:
            mom_data: Structured MoM data dictionary
            
        Returns:
            Validation result with issues, warnings, and quality score
        """
        issues = []
        warnings = []
        
        # Check for required sections
        required_sections = ['metadata', 'executive_summary', 'action_items']
        for section in required_sections:
            if section not in mom_data or not mom_data[section]:
                issues.append(f"Missing required section: {section}")
        
        # Validate metadata
        if 'metadata' in mom_data:
            metadata_issues = self._validate_metadata(mom_data['metadata'])
            warnings.extend(metadata_issues)
        
        # Validate action items
        if 'action_items' in mom_data:
            action_issues = self._validate_action_items(mom_data['action_items'])
            warnings.extend(action_issues)
        
        # Validate decisions
        if 'decisions' in mom_data:
            decision_issues = self._validate_decisions(mom_data['decisions'])
            warnings.extend(decision_issues)
        
        # Check for hallucination indicators
        if 'raw_output' in mom_data:
            hallucination_warnings = self._check_hallucination(mom_data['raw_output'])
            warnings.extend(hallucination_warnings)
        
        # Calculate quality score
        quality_score = self._calculate_quality_score(mom_data, issues, warnings)
        
        return {
            "is_valid": len(issues) == 0,
            "issues": issues,
            "warnings": warnings,
            "quality_score": quality_score,
            "recommendation": self._get_recommendation(quality_score)
        }
    
    def _validate_metadata(self, metadata: Dict) -> List[str]:
        """Validate metadata completeness"""
        warnings = []
        
        important_fields = ['title', 'date', 'attendees']
        for field in important_fields:
            if field not in metadata or not metadata[field]:
                warnings.append(f"Metadata missing important field: {field}")
        
        return warnings
    
    def _validate_action_items(self, action_items: List) -> List[str]:
        """Validate action items have required information"""
        warnings = []
        
        if not action_items:
            warnings.append("No action items found - verify if meeting had actionable outcomes")
            return warnings
        
        for idx, item in enumerate(action_items):
            if isinstance(item, list):
                # Table format: [#, description, owner, deadline, priority, dependencies, status]
                if len(item) < 4:
                    warnings.append(f"Action item {idx + 1} is incomplete")
                    continue
                
                # Check for owner
                if len(item) > 2 and (not item[2] or item[2].strip() in ['', '[Name]', 'TBD']):
                    warnings.append(f"Action item {idx + 1} missing owner assignment")
                
                # Check for deadline
                if len(item) > 3 and (not item[3] or item[3].strip() in ['', '[Date]', 'TBD']):
                    warnings.append(f"Action item {idx + 1} missing deadline")
        
        return warnings
    
    def _validate_decisions(self, decisions: List) -> List[str]:
        """Validate decisions have proper documentation"""
        warnings = []
        
        for idx, decision in enumerate(decisions):
            if isinstance(decision, list):
                # Table format: [#, decision, rationale, decision_maker, impact, date]
                if len(decision) < 3:
                    warnings.append(f"Decision {idx + 1} missing rationale or decision maker")
        
        return warnings
    
    def _check_hallucination(self, text: str) -> List[str]:
        """Check for potential hallucination indicators"""
        warnings = []
        
        # Phrases that indicate uncertainty or potential hallucination
        hallucination_phrases = [
            "it seems", "probably", "might have", "possibly", 
            "appears to", "likely", "perhaps", "maybe",
            "I think", "I believe", "presumably"
        ]
        
        text_lower = text.lower()
        found_phrases = []
        
        for phrase in hallucination_phrases:
            if phrase in text_lower:
                found_phrases.append(phrase)
        
        if found_phrases:
            warnings.append(f"Potential uncertainty detected with phrases: {', '.join(found_phrases)}")
        
        # Check for placeholder text
        placeholders = [
            "[unclear from transcript]", "[name not mentioned]", 
            "[date not specified]", "[tbd]", "[audio unclear]"
        ]
        
        placeholder_count = sum(1 for p in placeholders if p in text_lower)
        if placeholder_count > 5:
            warnings.append(f"High number of placeholders ({placeholder_count}) - transcript may be incomplete")
        
        return warnings
    
    def _calculate_quality_score(self, mom_data: Dict, issues: List, warnings: List) -> float:
        """
        Calculate quality score 0-100
        
        Scoring criteria:
        - Start with 100
        - Deduct 20 points per critical issue
        - Deduct 5 points per warning
        - Bonus points for completeness
        """
        score = 100.0
        
        # Deduct for issues and warnings
        score -= len(issues) * 20
        score -= len(warnings) * 5
        
        # Bonus for having key sections
        if mom_data.get('decisions'):
            score += 5
        if mom_data.get('action_items'):
            score += 5
        if mom_data.get('risks'):
            score += 3
        if mom_data.get('parking_lot'):
            score += 2
        
        # Ensure score is between 0 and 100
        return max(0.0, min(100.0, score))
    
    def _get_recommendation(self, quality_score: float) -> str:
        """Get recommendation based on quality score"""
        if quality_score >= 90:
            return "Excellent quality - ready for distribution"
        elif quality_score >= 75:
            return "Good quality - minor review recommended"
        elif quality_score >= 60:
            return "Acceptable quality - review and edit before distribution"
        elif quality_score >= 40:
            return "Poor quality - significant editing required"
        else:
            return "Very poor quality - consider regenerating with better transcript"

# Made with Bob
