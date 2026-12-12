import { useState } from "react";

function Counter() {
    const [count, setCount] = useState(0)
    let doubleCount = count * 2;
    
    function handleClick() {
        setCount(count+1);
    }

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