import { useEffect, useState } from "react";

function Counter() {
    const [count, setCount] = useState(0)
    let doubleCount = count * 2;
    
    function handleClick() {
        setCount(count+1);
    }

    // Runs on every render
    useEffect(() => {
        console.log("something changed!")
    })

    // Runs on the first render
    useEffect(() => {
        console.log("first render!")
    }, [])

    // Runs only when "count" changes
    // (when any dependency changes)
    useEffect(() => {
        console.log("count changed!")
    }, [count]) // [...] is the dependency array

    return(
        <div>
            <div onClick={handleClick}>
                Clicks: {count}
            </div>
            {/* anonymous function / arrow function / lambda function */}
             <div onClick={() => setCount(count+1)}>
                Clicks2: {count}
            </div>
            <div>
                Double: {doubleCount}
            </div>
        </div>
    )
}

export default Counter;