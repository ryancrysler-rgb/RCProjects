/* Elite Gameplan Generator, prototype CLI: node plan.js <course.json> <player.json> [fields.json] */
const P5 = require('/home/user/rc-greenlight/automation/par5-go.js');
const { plan } = require('./plan-core.js'), { resolve } = require('./distances.js');
const r = plan(require(process.argv[2]), require(process.argv[3]), process.argv[4] ? require(process.argv[4]) : null, P5, resolve);
console.log(JSON.stringify(r, null, 1));
