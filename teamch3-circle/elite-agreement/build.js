// TeamCH3 Elite agreement (draft for attorney review) + cover notes. Run: node build.js
const fs=require('fs');const d=require('docx');
const {Document,Packer,Paragraph,TextRun,Table,TableRow,TableCell,WidthType,ShadingType,BorderStyle,ImageRun,Header,Footer,PageNumber,HeadingLevel,AlignmentType,LevelFormat,TabStopType}=d;
const NAVY='253746',RED='C9432F';
// **bold**, [brackets] = highlighted blanks/decisions
const runs=(t,o={})=>t.split(/(\*\*.+?\*\*)/).flatMap(s=>{const b=/^\*\*/.test(s);const x=b?s.slice(2,-2):s;
  return x.split(/(\[[^\]]*\])/).filter(Boolean).map(y=>new TextRun({text:y,bold:b||o.bold,size:o.size,color:o.color,...(y[0]==='['?{shading:{type:ShadingType.CLEAR,fill:'FFF2A8'}}:{})}))});
const P=(t,o={})=>new Paragraph({children:runs(t,o),spacing:{after:o.after??120},keepNext:o.keepNext,keepLines:o.keepLines,alignment:o.align});
const H=t=>new Paragraph({heading:HeadingLevel.HEADING_1,children:[new TextRun(t)]});
const N=t=>new Paragraph({numbering:{reference:'cl',level:1},children:runs(t),spacing:{after:100}});
const S=t=>new Paragraph({numbering:{reference:'cl',level:0},heading:HeadingLevel.HEADING_2,children:[new TextRun(t)]});
const B=t=>new Paragraph({numbering:{reference:'bu',level:0},children:runs(t),spacing:{after:70}});
const line={style:BorderStyle.SINGLE,size:4,color:'C5CED6'};const bd={top:line,bottom:line,left:line,right:line};
const table=(w,rows,head)=>new Table({width:{size:w.reduce((a,b)=>a+b),type:WidthType.DXA},columnWidths:w,rows:rows.map((r,i)=>new TableRow({cantSplit:true,tableHeader:head&&i===0,children:r.map((c,j)=>new TableCell({width:{size:w[j],type:WidthType.DXA},borders:bd,margins:{top:70,bottom:70,left:110,right:110},
  shading:head&&i===0?{type:ShadingType.CLEAR,fill:NAVY}:(j===0?{type:ShadingType.CLEAR,fill:'F2F4F6'}:undefined),
  children:[].concat(c).map(t=>P(t,{after:0,bold:head&&i===0||undefined,color:head&&i===0?'FFFFFF':undefined}))}))}))});
const sig=(who,rows)=>[P('**'+who+'**',{keepNext:true,after:60}),new Table({width:{size:9720,type:WidthType.DXA},columnWidths:[5600,4120],rows:rows.map(r=>new TableRow({cantSplit:true,children:r.map((c,j)=>new TableCell({width:{size:[5600,4120][j],type:WidthType.DXA},borders:{top:{style:BorderStyle.NONE},left:{style:BorderStyle.NONE},right:{style:BorderStyle.NONE},bottom:{style:BorderStyle.NONE}},margins:{top:170,bottom:20,right:200},
  children:[new Paragraph({border:{top:{style:BorderStyle.SINGLE,size:6,color:NAVY,space:2}},spacing:{before:200,after:0},children:[new TextRun({text:c,size:18})]})]}))}))}),P('',{after:80})];
const styles={default:{document:{run:{font:'Arial',size:21,color:'1F2C38'},paragraph:{spacing:{line:264}}},
 title:{run:{font:'Arial',size:40,bold:true,color:NAVY},paragraph:{spacing:{before:0,after:80},keepNext:true}},
 heading1:{run:{font:'Arial',size:26,bold:true,color:RED},paragraph:{spacing:{before:260,after:110},keepNext:true}},
 heading2:{run:{font:'Arial',size:22,bold:true,color:NAVY},paragraph:{spacing:{before:200,after:80},keepNext:true}}}};
const numbering={config:[{reference:'cl',levels:[{level:0,format:LevelFormat.DECIMAL,text:'%1.',alignment:AlignmentType.LEFT,style:{paragraph:{indent:{left:560,hanging:560}}}},{level:1,format:LevelFormat.DECIMAL,text:'%1.%2',alignment:AlignmentType.LEFT,style:{run:{bold:false},paragraph:{indent:{left:560,hanging:560}}}}]},
 {reference:'bu',levels:[{level:0,format:LevelFormat.BULLET,text:'•',alignment:AlignmentType.LEFT,style:{paragraph:{indent:{left:420,hanging:260}}}}]}]};
const foot=t=>new Footer({children:[new Paragraph({tabStops:[{type:TabStopType.RIGHT,position:9720}],children:[new TextRun({text:t,size:16,color:'5A6B7A'}),new TextRun({children:['\tPage ',PageNumber.CURRENT,' of ',PageNumber.TOTAL_PAGES],size:16,color:'5A6B7A'})]})]});
const page={size:{width:12240,height:15840},margin:{top:1080,bottom:1000,left:1260,right:1260}};
const mk=(title,footer,children)=>new Document({title,creator:'TeamCH3',styles,numbering,sections:[{properties:{page},footers:{default:foot(footer)},children}]});
const T=t=>new Paragraph({heading:HeadingLevel.TITLE,children:[new TextRun(t)]});

const agreement=[
 T('TeamCH3 Elite Membership Agreement'),
 P('DRAFT FOR ATTORNEY REVIEW. Not for signature. Highlighted items need a decision or a fill-in.',{color:RED,bold:true,after:160}),
 P('This agreement is between **[TeamCH3 legal entity name, state and type]** (“TeamCH3”, “we”) and the member named below (“you”). Elite is for adults. You confirm that you’re at least 18 and aren’t joining as a Junior Basecamp member.'),
 H('Key terms'),
 table([2700,7020],[
  ['Member','Name: [__________]   Date of birth: [__________]   Email: [__________]'],
  ['Start date','[__________] (the date access opens)'],
  ['Term','**12 months from the start date. This is a binding commitment.** It ends after 12 months and does not renew automatically.'],
  ['Payment plan (choose one)',['☐ **Monthly:** 12 payments of US$999. **Total: US$11,988.**','☐ **Yearly:** one payment of US$9,990 at the start.']],
  ['Video conferences','2 a month (24 in the term)'],
  ['In-person visits','2 one-day visits in Florida during the term, on your own or coordinated with other Elite members'],
  ['Free trial','None'],
 ]),
 H('Terms'),
 S('What you get'),
 N('**Private coaching** with Claude Harmon III and Ryan Crysler, delivered through the conferences and visits below.'),
 N('**Two video conferences a month**, each about [45] minutes, with [Claude Harmon III and/or Ryan Crysler]. They may be [individual or with other Elite members].'),
 N('**Two in-person day visits** during the term, in Florida, at the Floridian or another location we agree with you. You choose whether to come on your own or to coordinate your visit with other members of the Elite Basecamp. A coordinated visit depends on the other members’ dates.'),
 N('**The Elite Basecamp**, limited to 8 members, RC Greenlight Data Services on the rounds you submit, and everything in the TeamCH3 Premier membership.'),
 N('We may change how the online community works or what it contains, but we won’t reduce the number of conferences or visits in this agreement.'),
 S('Scheduling'),
 N('We’ll offer conference times each month. If you give at least [24 hours’] notice, we’ll reschedule once within [30] days. A conference you miss without notice counts as used. Unused conferences don’t roll over to later months.'),
 N('Visit dates are agreed at least [30] days ahead and must be used within the term. If we can’t offer you reasonable dates before the term ends, we’ll extend the time to use the visit by [90] days.'),
 N('**[Travel, lodging, meals and personal expenses are your responsibility and are not included in the fee. Coaching, range and course access arranged by us on the visit day are included.]**'),
 N('If we cancel a conference or visit, or weather prevents a visit, we’ll make it up at no cost. If we can’t make it up within [60] days, we’ll refund its fair share of the fee.'),
 N('If Claude Harmon III or Ryan Crysler is unavailable, the other may lead the session. If **both** are unavailable for more than [45] days in a row, you may end this agreement and we’ll refund any prepaid fee for the unused part of the term.'),
 S('Fees and payment'),
 N('You authorize TeamCH3 and its payment processor to charge your card for the plan you chose: on the monthly plan, US$999 on the start date and then once a month for 11 more months. Fees are in US dollars and don’t include any taxes that apply.'),
 N('If a payment fails, we’ll tell you and you’ll have [10] days to fix it. If you don’t, we may pause access until your account is current. A pause you cause doesn’t extend the term or reduce what you owe.'),
 N('**Founding rate.** If you renew without a break, your fee stays at US$999 a month (or US$9,990 a year) for as long as you remain an Elite member.'),
 S('Your 12-month commitment'),
 N('**You are committing to the full 12 months. After the 3-business-day cancellation period in Section 5, you can’t cancel for convenience.** Only 8 places exist, and we hold yours and plan our coaching time around it.'),
 N('If you stop early for a reason not listed in Section 5, the monthly payments still to come remain due on their normal dates, and a yearly payment isn’t refundable. If we fill your place, we’ll stop charging you, or refund you, for the period the new member pays for.'),
 N('Near the end of the term we’ll ask whether you want to renew. Renewal needs a new written agreement from both of us.'),
 S('Ending this agreement early'),
 N('**First 3 business days.** You may cancel for any reason by written notice within 3 business days after you sign, and we’ll refund everything you paid within 30 days.'),
 N('**Medical.** If a doctor certifies that an injury, illness or disability prevents you from using a substantial part of the coaching, you may pause for up to [3] months or end this agreement. This agreement also ends if you die. We’ll refund any prepaid fee for the unused part of the term within 30 days, and no more payments are due.'),
 N('**Our breach.** You may end this agreement if we materially break it and don’t fix the problem within [15] days after your written notice. We’ll refund any prepaid fee for the unused part of the term and for sessions we owed you.'),
 N('**Your conduct.** We may suspend or end your membership for serious or repeated breach of Section 6 or for non-payment. Except for safety, serious misconduct or illegal activity, we’ll give you written notice and [10] days to fix the problem first. Section 4.2 then applies.'),
 N('**Our choice.** If we end Elite for any other reason, we’ll refund any prepaid fee for the unused part of the term and no more payments are due.'),
 S('Conduct, privacy and content'),
 N('Follow the TeamCH3 Community Rules, venue rules and coaches’ safety instructions, and treat members and staff with respect.'),
 N('Keep private what other Elite members share. Neither of us will record a conference unless everyone on it agrees first.'),
 N('Your account is for you only. TeamCH3 materials stay ours. You may use them for your own game, but not copy, sell or share them.'),
 N('Your round data stays yours. You allow us and RC Greenlight to use it to coach you and run the service. We won’t sell it, and we’ll delete it on request unless the law requires us to keep it.'),
 N('**Photos and video (optional).** ☐ Yes  ☐ No: TeamCH3 may use your name, image and playing results to promote TeamCH3. Saying no doesn’t affect the membership, and you can change your mind for future use at any time.'),
 S('Health, risk and release'),
 N('Golf and golf training involve physical effort and risks, including being hit by a ball or club, strains and falls, heat, lightning, uneven ground and golf cart accidents. You confirm you’re fit to take part, and you’ll tell us about any condition that affects safety. Our coaching isn’t medical advice.'),
 N('**YOU ACCEPT THESE RISKS. TO THE FULLEST EXTENT FLORIDA LAW ALLOWS, YOU RELEASE [TEAMCH3 LEGAL ENTITY], CLAUDE HARMON III, RYAN CRYSLER, [THE FLORIDIAN / VENUE OWNER] AND THEIR COACHES, STAFF AND AGENTS FROM CLAIMS FOR INJURY, DEATH OR PROPERTY DAMAGE ARISING FROM TAKING PART, INCLUDING CLAIMS CAUSED BY THEIR NEGLIGENCE.** This doesn’t release gross negligence or intentional misconduct.'),
 S('No guarantees and limits on liability'),
 N('We’ll coach with reasonable skill and care, but we don’t promise any score, ranking, scholarship, tour status or other result. You’re responsible for checking any amateur, school or tour rules that apply to you.'),
 N('Except for injury claims (covered by Section 7), gross negligence, intentional misconduct and anything the law doesn’t allow us to limit, neither of us is liable for indirect losses, and our total liability is limited to the fees payable for the 12-month term.'),
 S('General'),
 N('**Problems and disputes.** Tell us first. We’ll both try in good faith to settle any dispute within 30 days, then through mediation if we both agree. Florida law applies, and disputes go to the state or federal courts serving [Martin County, Florida]. [Each side pays its own legal fees.]'),
 N('**Consumer rights.** Nothing here removes rights that the law where you live gives you and that can’t be waived, including any longer cancellation period.'),
 N('**Events outside our control.** Neither of us is in breach for delays caused by events such as storms, illness outbreaks or government orders. This doesn’t excuse payment for services already provided or remove your rights under Section 2.4.'),
 N('**Notices** must be in writing. Email is fine: to you at the address above, and to us at [TeamCH3 notice email] with a copy to [mailing address].'),
 N('**Whole agreement.** This agreement and the TeamCH3 Community Rules are our whole agreement. If they conflict with a web page, checkout page or the Community Rules, this agreement controls. Changes must be in writing and signed by both of us.'),
 N('You may not transfer your membership. We may transfer this agreement only with the TeamCH3 business, and only if the services stay the same. If part of this agreement can’t be enforced, the rest still applies. Electronic signatures are valid.'),
 H('Signatures'),
 P('**BINDING 12-MONTH COMMITMENT. By signing, you agree to pay US$11,988 in 12 monthly payments of US$999, or US$9,990 in one payment, depending on the plan you chose. There is no free trial.**',{size:22,keepNext:true,keepLines:true}),
 P('**YOUR RIGHT TO CANCEL: You may cancel this agreement without penalty within 3 days, not counting weekends and holidays, after you sign it, by sending written notice to [TeamCH3 notice email and mailing address]. We will refund all money you paid within 30 days. You may also cancel and receive a refund for the unused part of the term if you die or a doctor certifies that you are physically unable to use a substantial part of the services.**',{size:22,keepNext:true,keepLines:true}),
 ...sig('Member',[['Signature','Date'],['Printed name','Date of birth']]),
 ...sig('[TeamCH3 legal entity name]',[['Signature','Date'],['Printed name','Title']]),
];

const notes=[
 T('Elite agreement: decisions and attorney notes'),
 P('For Ryan and TeamCH3’s attorney. Prepared December 30, 2026. This is a working draft, not legal advice. A Florida attorney should review the agreement before anyone signs or pays.',{after:160}),
 H('What Ryan has already decided'),
 B('US$999 a month or US$9,990 a year, no free trial, 8 members, by application.'),
 B('2 video conferences a month and 2 one-day visits a year in Florida, on their own or coordinated with other Elite members.'),
 B('Adults only. No juniors in Elite.'),
 B('A binding 12-month commitment. Founding members keep their rate while they stay.'),
 H('Decisions still needed'),
 table([600,3720,5400],[
  ['#','Decision','What the draft says now'],
  ['1','Which business signs and gets paid','Blank. It should match the business on the Stripe account.'],
  ['2','Who pays for travel','The member. We cover coaching and course access on the day.'],
  ['3','Conference length and format','About 45 minutes, with Claude and/or Ryan, individual or group.'],
  ['4','What happens if someone quits','Remaining payments stay due, but stop for any period a new member pays for that place.'],
  ['5','Injury or illness','Pause up to 3 months, or end it with a refund for the unused time.'],
  ['6','What happens after 12 months','It ends. Renewal is a new agreement at the founding rate.'],
  ['7','Minimum age','18, and not a Junior Basecamp member. Juniors run to 19, so an 18 or 19-year-old has to choose one.'],
  ['8','Where disputes are heard','Martin County, Florida, each side paying its own legal fees.'],
 ],true),
 H('Points for the attorney'),
 B('**Early exit.** Section 4.2 keeps payments due on schedule with a credit if the place is refilled, instead of charging a lump sum. Please confirm it holds up as damages and not a penalty.'),
 B('**Automatic renewal.** Section 501.165, Florida Statutes, requires written notice 30 to 60 days before the cancellation deadline when a contract of 12 months or more renews for more than one month. The draft avoids this by not renewing automatically.'),
 B('**Health studio law.** Sections 501.012 to 501.019 cover paid instruction in “a program of physical exercise”. Does Elite fall under it, given the fitness work and gym access? If so, registration and security rules may apply. As a precaution, the draft includes a 3-business-day right to cancel and a medical exit, both stated next to the signature. It does not include every term section 501.017 requires.'),
 B('**Adult release.** Please confirm Section 7.2 is clear enough to release negligence under Florida law.'),
 B('**Members outside Florida.** Many may live in the UAE, Thailand, the UK, the EU or other US states. Section 9.2 keeps their local rights. Please check cancellation and subscription rules for the places we sell to first.'),
 B('**Online checkout.** The federal Restore Online Shoppers’ Confidence Act (ROSCA) and state subscription laws may apply to recurring card charges. Please review the checkout wording with this agreement.'),
 B('**Claude and the Floridian.** Is there a written agreement that lets TeamCH3 promise Claude’s time and use the Floridian? Does insurance cover the visits?'),
 H('Before taking a payment'),
 B('**Finish the Elite checkout in Circle.** The monthly plan now takes exactly 12 payments of US$999. The yearly plan is still a renewing subscription and should become a single payment of US$9,990 to match the agreement.'),
 B('**Sign first, pay second.** Send the Elite checkout link only after both sides have signed.'),
 B('**Match the wording.** The website and checkout say “binding 12-month commitment”. Add the 3-day cancellation right and the medical exit once the attorney approves them.'),
 H('Sources'),
 P('Read on December 30, 2026, on the Florida Senate website (m.flsenate.gov/Statutes): sections 501.165, 501.0125, 501.013 and 501.017. The ROSCA point comes from secondary articles and was not checked against the law itself.'),
];
const out=[['TeamCH3 Elite Membership Agreement - DRAFT.docx','TeamCH3 Elite Membership Agreement · Draft, December 30, 2026',agreement],['Elite agreement - decisions and attorney notes.docx','Confidential · TeamCH3 Elite agreement notes',notes]];
(async()=>{for(const [f,t,c] of out)fs.writeFileSync(f,await Packer.toBuffer(mk(f.replace('.docx',''),t,c)))})();
