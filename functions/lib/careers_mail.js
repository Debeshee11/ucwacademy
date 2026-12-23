/* Careers: the emails. Plain, short and human. Each one tells the person where they stand and what happens next. */
const { ROLES, LEVELS, STAGES, SLA_DAYS } = require("./careers_core");
const SITE = "https://ucwacademy.in/";
const link = (id, token) => `${SITE}#/careers/me?t=${id}.${token}`;
const role = a => `${ROLES[a.role]} (${LEVELS[a.level]})`;
const first = a => String(a.name || "there").split(" ")[0];
const sign = "Team UpperCrust Wealth\nucwacademy.in";
const KEEP = `P.S. While you are here: UpperCrust Academy has short lessons and a Daily five practice on money, markets and advice, and many applicants use it between seasons. Have a look whenever you like: ${SITE}#/quiz/daily?from=careers\n\n`;
const WAIT = `P.S. While you wait, you can try the Daily five on UpperCrust Academy, five quick practice questions with no sign-up needed: ${SITE}#/quiz/daily?from=careers\n\n`;

function build(kind, a, x = {}) {
  const hi = `Hi ${first(a)},\n\n`;
  const L = x.link || "";
  switch (kind) {
    case "ack": return { s: `We received your application: ${role(a)}`,
      t: `${hi}Thank you for applying for ${role(a)} at UpperCrust Wealth.${a.refNo ? ` Your reference is ${a.refNo}.` : ""} Your application is in, and every application gets a reply from us.\n\nWhat happens next:\n1. Complete 5 short online stages: ${STAGES.map(s => s.name).join(", ")}.\n2. We review the results and tell you the outcome within ${SLA_DAYS} days of your last stage.\n\nYour private link (keep it safe, it is how you come back):\n${L}\n\nYou can take the stages in your own time, one at a time. Each stage is timed once you start it.\n\n${sign}` };
    case "resume": return { s: "Your link to continue your application", t: `${hi}Here is your link to continue your application for ${role(a)}:\n${L}\n\n${sign}` };
    case "nudge1": return { s: `Your ${ROLES[a.role]} application is waiting for you`, t: `${hi}Your application for ${role(a)} is still open and the next stage is ready: ${x.stage || ""}.\n\nContinue here:\n${L}\n\nIt takes about ${x.mins || 30} minutes.\n\n${sign}` };
    case "nudge2": return { s: `Last reminder: finish your ${ROLES[a.role]} application`, t: `${hi}This is a final reminder. If you would still like to be considered for ${role(a)}, please continue here within the next 7 days:\n${L}\n\nIf you have changed your mind, no reply is needed.\n\n${sign}` };
    case "lapsed": return { s: "Your application has been closed for now", t: `${hi}We have not seen progress on your application for ${role(a)} for a while, so we have closed it for now. You are welcome to apply again whenever you are ready.\n\n${KEEP}${sign}` };
    case "alldone": return { s: "All stages complete: what happens next", t: `${hi}You have completed all stages for ${role(a)}. Thank you for the effort.\n\nOur team reviews every completed application. You will hear from us with a decision within ${SLA_DAYS} days.\n\n${WAIT}${sign}` };
    case "knockout": return { s: `Update on your application: ${role(a)}`, t: `${hi}Thank you for taking the ${x.stage || "test"} stage for ${role(a)}.\n\nAfter careful review, we will not be taking your application further for this role at this time. This is based on your result in this stage, and it does not say anything about your potential.\n\nWe would like you to try again in the future, and we wish you the very best.\n\n${KEEP}${sign}` };
    case "shortlisted": return { s: `Good news: you are shortlisted for ${role(a)}`, t: `${hi}You have been shortlisted for ${role(a)} at UpperCrust Wealth. A member of our team will contact you shortly about the next step.\n\n${x.note ? x.note + "\n\n" : ""}${sign}` };
    case "interview": return { s: `Interview invitation: ${role(a)}`, t: `${hi}We would like to invite you to an interview for ${role(a)}.\n\n${x.note || "Our team will share the time and the format with you shortly."}\n\n${sign}` };
    case "offer": return { s: `Your offer from UpperCrust Wealth: ${role(a)}`, t: `${hi}We are delighted to take this forward with you for ${role(a)}.\n\n${x.note || "Our team will send the details in a separate email."}\n\n${sign}` };
    case "hold": return { s: `Your application is on hold: ${role(a)}`, t: `${hi}Thank you for your application for ${role(a)}. We are holding it for now, as we are reviewing it against the openings available. We will write to you again with a clear outcome.\n\n${sign}` };
    case "rejected": return { s: `Update on your application: ${role(a)}`, t: `${hi}Thank you for the time and effort you put into your application for ${role(a)}. After careful consideration, we will not be moving ahead with you for this role.\n\n${x.note ? x.note + "\n\n" : ""}We encourage you to apply again in the future.\n\n${KEEP}${sign}` };
    case "reset": return { s: `We fixed a problem with your ${x.stage || "assessment"} stage: ${role(a)}`, t: `${hi}While you were taking the ${x.stage || "assessment"} stage for ${role(a)}, a technical problem on our side stopped the questions from loading, and the clock ran out. That was not your fault.\n\nWe have reset the stage, and you will get the full time again. Your application is open again. You can continue here:\n${x.link || ""}\n\nWe are sorry for the trouble, and thank you for your patience.\n\n${sign}` };
    case "digest": return { s: `Careers: ${x.over} applications are past ${SLA_DAYS} days with no decision`, t: `${x.over} completed applications have waited more than ${SLA_DAYS} days for a decision.\n${x.list || ""}\n\nOpen the pipeline: ${SITE}#/careers-admin` };
    default: throw new Error("unknown mail " + kind);
  }
}
const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const html = t => `<div style="font:15px/1.55 -apple-system,Segoe UI,Roboto,sans-serif;color:#2B2118;max-width:560px">${esc(t).replace(/\n/g, "<br>").replace(/(https?:\/\/[^\s<]+)/g, '<a href="$1">$1</a>')}</div>`;

module.exports = { build, link, html, SITE };
