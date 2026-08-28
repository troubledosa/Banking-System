async function getAccount() {
    const accountId = document.getElementById("accountId").value;

    const response = await fetch(`/accounts/${accountId}`);
    const data = await response.json();

    const result = document.getElementById("accountResult");

    if (!response.ok) {
        result.className = "error";
        result.textContent = data.detail;
        return;
    }

    result.className = "";
    result.innerHTML = "";

    const accountTitle = document.createElement("div");
    accountTitle.className = "account-title";
    accountTitle.textContent = `Account #${data.id}`;

    const userId = document.createElement("div");
    userId.className = "account-user";
    userId.textContent = `User ID: ${data.user_id}`;

    const balanceLabel = document.createElement("div");
    balanceLabel.className = "balance-label";
    balanceLabel.textContent = "Balance";

    const balance = document.createElement("div");
    balance.className = "balance";
    balance.textContent = `${Number(data.balance).toFixed(2)} ₽`;

    result.appendChild(accountTitle);
    result.appendChild(userId);
    result.appendChild(balanceLabel);
    result.appendChild(balance);

    document.getElementById("depositAccountId").value = data.id;
    document.getElementById("withdrawAccountId").value = data.id;
    
    await getTransactions();
}

async function deposit() {
    const accountId = document.getElementById("depositAccountId").value;
    const amount = document.getElementById("depositAmount").value;

    const response = await fetch(`/accounts/${accountId}/deposit`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            amount: Number(amount)
        })
    });

    const data = await response.json();

    const result = document.getElementById("depositResult");

    if (!response.ok) {
        result.className = "error";
        result.textContent = data.detail;
        return;
    }

    result.className = "success";
    result.textContent = "Deposit completed";

    await getAccount();
}

async function withdraw() {
    const accountId = document.getElementById("withdrawAccountId").value;
    const amount = document.getElementById("withdrawAmount").value;

    const response = await fetch(`/accounts/${accountId}/withdraw`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            amount: Number(amount)
        })
    });

    const data = await response.json();

    const result = document.getElementById("withdrawResult");

    if (!response.ok) {
        result.className = "error";
        result.textContent = data.detail;
        return;
    }

    result.className = "success";
    result.textContent = "Withdraw completed";

    await getAccount();
}

async function transfer() {
    const fromAccountId = document.getElementById("fromAccountId").value;
    const toAccountId = document.getElementById("toAccountId").value;
    const amount = document.getElementById("transferAmount").value;

    const response = await fetch("/transfers", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            from_account_id: Number(fromAccountId),
            to_account_id: Number(toAccountId),
            amount: Number(amount)
        })
    });

    const data = await response.json();

    const result = document.getElementById("transferResult");

    if (!response.ok) {
        result.className = "error";
        result.textContent = data.detail;
        return;
    }

    result.className = "success";
    result.textContent =
        `Transfer completed: ${amount} from account ${data.from_account_id} to account ${data.to_account_id}.`;
    
    document.getElementById("fromAccountId").value = data.from_account_id;
    await getAccount();
}

async function getTransactions() {
    const accountId = document.getElementById("accountId").value;

    const response = await fetch(
        `/accounts/${accountId}/transactions`
    );

    const data = await response.json();

    const result = document.getElementById("transactionsResult");

    if (!response.ok) {
        result.textContent = data.detail;
        return;
    }

    result.innerHTML = "";

    if (data.length === 0) {
        result.textContent = "No transactions";
        return;
    }

    const table = document.createElement("table");

    const header = document.createElement("tr");

    header.innerHTML = `
        <th>Type</th>
        <th>Amount</th>
        <th>Date</th>
    `;

    table.appendChild(header);

    data.forEach(transaction => {
        const row = document.createElement("tr");

        const type = document.createElement("td");
        type.textContent = transaction.transaction_type;

        const amount = document.createElement("td");
        amount.textContent = transaction.amount;

        const date = document.createElement("td");
        date.textContent = new Date(
            transaction.timestamp
        ).toLocaleString();

        row.appendChild(type);
        row.appendChild(amount);
        row.appendChild(date);

        table.appendChild(row);
    });

    result.appendChild(table);
    
}

async function createUser() {
    const name = document.getElementById("userName").value;

    const response = await fetch("/users", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            name: name
        })
    });

    const data = await response.json();

    const result = document.getElementById("createUserResult");

    if (!response.ok) {
        result.className = "error";
        result.textContent = data.detail;
        return;
    }

    result.className = "success";
    result.textContent =
        `User created: #${data.id}, ${data.name}`;
}

async function getUser() {
    const userId = document.getElementById("userId").value;

    const response = await fetch(`/users/${userId}`);
    const data = await response.json();

    const result = document.getElementById("userResult");

    if (!response.ok) {
        result.className = "error";
        result.textContent = data.detail;
        return;
    }

    result.className = "";
    result.innerHTML = "";

    const userTitle = document.createElement("div");
    userTitle.className = "account-title";
    userTitle.textContent = `User #${data.id}`;

    const userName = document.createElement("div");
    userName.className = "account-user";
    userName.textContent = `Name: ${data.name}`;

    result.appendChild(userTitle);
    result.appendChild(userName);

    await getUserAccounts(data.id);
}

async function getUserAccounts(userId) {
    const response = await fetch(`/users/${userId}/accounts`);
    const data = await response.json();

    const result = document.getElementById("userResult");

    if (!response.ok) {
        result.className = "error";
        result.textContent = data.detail;
        return;
    }

    const accountsTitle = document.createElement("h3");
    accountsTitle.textContent = "Accounts";

    result.appendChild(accountsTitle);

    if (data.length === 0) {
        const empty = document.createElement("div");
        empty.textContent = "No accounts";
        result.appendChild(empty);
        return;
    }

    data.forEach(account => {
        const accountItem = document.createElement("div");

        accountItem.textContent =
            `Account #${account.id} — Balance: ${Number(account.balance).toFixed(2)} ₽`;

        result.appendChild(accountItem);
    });
}

async function createAccount() {
    const userId = document.getElementById("createAccountUserId").value;
    const balance = document.getElementById("createAccountBalance").value;

    const response = await fetch("/accounts", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            user_id: Number(userId),
            balance: Number(balance)
        })
    });

    const data = await response.json();

    const result = document.getElementById("createAccountResult");

    if (!response.ok) {
        result.className = "error";
        result.textContent = data.detail;
        return;
    }

    result.className = "success";
    result.textContent =
        `Account created: #${data.id}, balance ${Number(data.balance).toFixed(2)} ₽`;
}