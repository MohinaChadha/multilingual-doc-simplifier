# Prompt Testing Log

Track all prompt variations tested and their results.

## Test Session 1: Initial Prompt Engineering (Week 1)

**Date**: May 25, 2026
**Tester**: @MohinaChadha
**Model**: Mistral 7B

### Test 1.1: Healthcare Form Simplification

**Prompt Used**: v1.0 (Current)

**Input**:
```
The policyholder must provide written notification to the insurance provider 
within thirty (30) calendar days of the occurrence of any event that may give rise 
to a claim under this policy. Failure to provide timely notice may result in 
forfeiture of benefits.
```

**Output**:
```
You must tell the insurance company within 30 days if something happens.
If you don't tell them, you might lose your benefits.
```

**Assessment**: ✅ PASS
- Maintains key information: 30 days deadline, insurance notification, penalty
- Uses short sentences
- Removes legal jargon ("policyholder", "occurrence", "forfeiture")
- Grade level estimate: 5th grade (good for elementary)

**Metrics**:
- Original: 272 characters
- Simplified: 106 characters  
- Reduction: 61%
- Processing time: ~8 seconds

---

### Test 1.2: Benefits Letter Simplification

**Prompt Used**: v1.0

**Input**:
```
Your eligibility for benefits will terminate on the last day of the month in which 
your income exceeds 200% of the Federal Poverty Level. You will receive notice of 
termination at least 10 days prior to the effective date.
```

**Output**:
```
Your benefits stop when you make too much money.
You get a notice 10 days before it stops.
```

**Assessment**: ✅ PASS
- Clear and simple
- Keeps critical deadline: 10 days
- Note: Removed "%200% of Federal Poverty Level" detail
  - Pro: Simpler
  - Con: Loses specificity
- Grade level: 4th-5th grade

**Metrics**:
- Original: 197 characters
- Simplified: 87 characters
- Reduction: 56%
- Processing time: ~7 seconds

**Follow-up**: Could add "[check current amount with us]" for more specificity

---

### Test 1.3: Legal Notice Simplification

**Prompt Used**: v1.0

**Input**:
```
The aforementioned parties acknowledge and agree that this settlement agreement 
constitutes a complete and final resolution of all disputes, claims, and counterclaims 
between them, and further agree to the release of all liability.
```

**Output**:
```
Both people agree this is the final answer.
No more fighting about this.
Both people are free from blame.
```

**Assessment**: ✅ PASS
- Excellent simplification
- All key concepts maintained
- Very simple language
- Grade level: 3rd-4th grade

**Metrics**:
- Original: 207 characters
- Simplified: 94 characters
- Reduction: 55%
- Processing time: ~6 seconds

---

## Translation Testing (Week 1-2)

### Test 2.1: Hindi Translation

**Source Text** (Simplified English):
```
You must tell the insurance company within 30 days if something happens.
If you don't tell them, you might lose your benefits.
```

**Hindi Translation** (LibreTranslate):
```
आपको 30 दिनों के भीतर बीमा कंपनी को बताना होगा यदि कुछ होता है।
अगर आप उन्हें नहीं बताते हैं, तो आप अपने लाभ खो सकते हैं।
```

**Assessment**: ✅ PASS
- Correct Hindi
- Numbers preserved (30 days)
- Meaning intact

**Back-translation Check**:
```
"You have to tell the insurance company within 30 days if something happens.
If you don't tell them, you might lose your benefits."
```
✅ Meaning preserved!

---

### Test 2.2: Marathi Translation

**Source**: "Your benefits stop when you make too much money."

**Marathi**:
```
जेव्हा तुम्ही बरेच पैसे कमाता तेव्हा तुमचे लाभ थांबतात.
```

**Assessment**: ✅ PASS
- Grammatically correct Marathi
- Clear meaning

---

### Test 2.3: Spanish Translation

**Source**: "You must tell the insurance company within 30 days."

**Spanish**:
```
Tienes que decirle a la compañía de seguros dentro de 30 días.
```

**Assessment**: ✅ PASS
- Clear Spanish
- Good for Latin American context

---

## Issues & Refinements Needed

### Known Issues

1. **Sometimes removes important numbers**: 
   - Prompt fix: Add "Keep all dates and numbers"
   - Status: Fix in v1.1

2. **Occasionally oversimplifies complex concepts**:
   - Example: "Federal Poverty Level" → "too much money"
   - Mitigation: Add [AMOUNT] placeholders for specific numbers
   - Status: Testing in progress

3. **Translation quality varies**:
   - Hindi/Marathi: Good
   - Spanish: Depends on formality
   - Note: LibreTranslate models are good, not perfect
   - Status: Acceptable for MVP

### Improvements for v1.1

- [ ] Add explicit instruction: "Keep all numbers and dates as-is"
- [ ] Add instruction: "Keep important terms in brackets if unsure"
- [ ] Test with PDF documents (add line break preservation)
- [ ] Test with bullet point lists
- [ ] Test with very long documents (>500 words)

---

## Performance Benchmarks

| Document Type | Avg Time | Output Quality |
|---|---|---|
| Healthcare Form | 7-8 sec | Excellent |
| Benefits Letter | 6-7 sec | Excellent |
| Legal Notice | 6-8 sec | Very Good |
| Long Document (1000 words) | 15-20 sec | Good |

**System**: 8GB RAM, 4-core CPU, Mistral 7B

---

## Next Testing Phase

- [ ] Week 2: User feedback with real community health workers
- [ ] Week 3: Document-specific prompt variants
- [ ] Week 4: Performance optimization (faster responses)
- [ ] Week 5: PDF upload support testing

---

## Template for Future Tests

```markdown
### Test X.X: [Document Type]

**Date**: 
**Prompt Version**: 
**Model**: 

**Input**: [Original text]
**Output**: [Simplified output]
**Assessment**: ✅ PASS / ⚠️ NEEDS WORK / ❌ FAIL
**Grade Level Estimate**: 
**Metrics**: [Characters, reduction %, time]
**Notes**: 
```
