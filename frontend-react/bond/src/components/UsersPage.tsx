import { useEffect, useState } from "react";

function UsersPage() {
    const [users, setUsers] = useState([]);

    async function getUsers() {
        const res = await fetch("/api/users")
        const data = await res.json()
        console.log(data)
        // setUsers(data)
    }

    useEffect(() => {
       getUsers()
    }, [])
    
    return (
        <div>

        </div>
    )
}

export default UsersPage;