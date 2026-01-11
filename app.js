async function compare() {
  const response = await fetch("http://localhost:8000/compare", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      options: ["aws_lambda", "ec2"],
      constraints: ["low cost", "scalability", "control"]
    })
  });

  const data = await response.json();
  document.getElementById("output").innerText =
    JSON.stringify(data, null, 2);
}
