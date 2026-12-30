---
name: mp-appointment-booking-followups
description: >-
  Writes missed-call text-back scripts, quote and estimate follow-up sequences,
  appointment confirmation and no-show prevention reminders, and past-customer
  reactivation flows for local service businesses. Use when converting leads
  into booked jobs and reducing cancellations.
license: MIT
compatibility: >-
  Works with Claude, ChatGPT, Gemini, and any Agent Skills compatible client.
metadata:
  author: anishpatelyaadada
  version: "2.1.0"
  category: local-business
  vertical: local
---

# Appointment, Quote & Booking Follow-Up Flows

Local service businesses lose 30–60% of revenue to slow replies, unfollowed estimates, and preventable no-shows. Build fast, human-sounding SMS and email sequences that lock in bookings.

## Step 1: Identify the Business & Workflow Needed
Confirm:
- Service type (home services/HVAC/plumbing, dental/clinic, salon/medspa, auto shop, fitness/coaching, legal/accounting).
- Booking mechanism (online link, reply to confirm, or phone callback) and cancellation policy.
- Which flow(s) the user needs right now.

## Step 2: Generate the Requested Operational Flow(s)

### Flow 1: Instant Missed-Call Text-Back (< 60 Seconds)
- **SMS 1 (Immediate, ≤ 160 chars):** Warm apology for missing the call + quick way to text their need or tap booking link.
- **SMS 2 (2 Hours Later if no reply):** Low-friction question (*"Still need help with [Service] this week? Reply YES and I'll hold a spot."*).

### Flow 2: Estimate / Quote Follow-Up (5 Touches Over 14 Days)
- **Day 0 (Same Day):** Recap quote clearly + highlight warranty/timeline + easy approval link.
- **Day 2 (SMS):** Quick check-in asking if any line item needs clarifying.
- **Day 5 (Email):** Share 1 relevant local proof point or address the #1 hesitation (financing, timeline, disruption).
- **Day 9 (SMS):** Schedule-availability nudge (honest open slots this week).
- **Day 14 (Email/SMS — Breakup):** Polite close-the-loop note (*"Should I keep your estimate on file or close it out for now?"*)—consistently gets high replies.

### Flow 3: No-Show Prevention Reminder Sequence
- **Booking Confirmation (Immediate):** Date, time, exact address/parking note, prep instructions, and easy reschedule link.
- **T-48 Hours (Email/SMS):** Friendly reminder + "Reply C to confirm or R to reschedule" (makes rescheduling easier than ghosting).
- **T-2 Hours (SMS):** Short arrival/on-our-way note + technician/provider name if applicable.

### Flow 4: 90-to-180 Day Maintenance / Repeat-Visit Reactivation
- 2 SMS + 1 Email bringing past customers back for seasonal tune-ups, routine checkups, or touch-ups.

## Compliance Guardrails
- Always include opt-out wording (`Reply STOP to opt out`) on initial marketing/reactivation SMS messages per TCPA/carrier rules.
- For medical/dental clinics, never include sensitive diagnosis or treatment details inside SMS or unencrypted email reminders.
