const res = await fetch("https://prod-main-api-704464-00tre1p1erm.compute.instacloud-edge.com/api/v1/public/randomusers/user/random");
const { data, message } = await res.json();

console.log(message, data);w