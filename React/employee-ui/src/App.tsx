import { useEffect, useState } from "react";
import "./App.css";

function App() {
  const [data, setData] = useState([]);
  useEffect(() => {
    const fetchData = async () => {
      try {
        const fetchedData = await fetch("http://localhost:8001/employee");
        const result = await fetchedData.json();
        setData(result);
      } catch (error) {
        console.log("data fetch failed: ", error);
      }
    };
    fetchData();
  }, []);
  return (
    <>
      <div className="">
        <h1>Hello Employees</h1>
        <ul>
           {data.map((emp)=>(
            <li key={emp.id}> {emp.name} - {emp.dept} - ₹{emp.salary}</li>
            
           ))}
        </ul>
      </div>
    </>
  );
}

export default App;
