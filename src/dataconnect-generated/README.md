# Generated TypeScript README
This README will guide you through the process of using the generated JavaScript SDK package for the connector `example`. It will also provide examples on how to use your generated SDK to call your Data Connect queries and mutations.

***NOTE:** This README is generated alongside the generated SDK. If you make changes to this file, they will be overwritten when the SDK is regenerated.*

# Table of Contents
- [**Overview**](#generated-javascript-readme)
- [**Accessing the connector**](#accessing-the-connector)
  - [*Connecting to the local Emulator*](#connecting-to-the-local-emulator)
- [**Queries**](#queries)
  - [*GetCropInstancesForField*](#getcropinstancesforfield)
  - [*ListFields*](#listfields)
- [**Mutations**](#mutations)
  - [*AddNewEquipment*](#addnewequipment)
  - [*UpdateTaskStatus*](#updatetaskstatus)

# Accessing the connector
A connector is a collection of Queries and Mutations. One SDK is generated for each connector - this SDK is generated for the connector `example`. You can find more information about connectors in the [Data Connect documentation](https://firebase.google.com/docs/data-connect#how-does).

You can use this generated SDK by importing from the package `@dataconnect/generated` as shown below. Both CommonJS and ESM imports are supported.

You can also follow the instructions from the [Data Connect documentation](https://firebase.google.com/docs/data-connect/web-sdk#set-client).

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig } from '@dataconnect/generated';

const dataConnect = getDataConnect(connectorConfig);
```

## Connecting to the local Emulator
By default, the connector will connect to the production service.

To connect to the emulator, you can use the following code.
You can also follow the emulator instructions from the [Data Connect documentation](https://firebase.google.com/docs/data-connect/web-sdk#instrument-clients).

```typescript
import { connectDataConnectEmulator, getDataConnect } from 'firebase/data-connect';
import { connectorConfig } from '@dataconnect/generated';

const dataConnect = getDataConnect(connectorConfig);
connectDataConnectEmulator(dataConnect, 'localhost', 9399);
```

After it's initialized, you can call your Data Connect [queries](#queries) and [mutations](#mutations) from your generated SDK.

# Queries

There are two ways to execute a Data Connect Query using the generated Web SDK:
- Using a Query Reference function, which returns a `QueryRef`
  - The `QueryRef` can be used as an argument to `executeQuery()`, which will execute the Query and return a `QueryPromise`
- Using an action shortcut function, which returns a `QueryPromise`
  - Calling the action shortcut function will execute the Query and return a `QueryPromise`

The following is true for both the action shortcut function and the `QueryRef` function:
- The `QueryPromise` returned will resolve to the result of the Query once it has finished executing
- If the Query accepts arguments, both the action shortcut function and the `QueryRef` function accept a single argument: an object that contains all the required variables (and the optional variables) for the Query
- Both functions can be called with or without passing in a `DataConnect` instance as an argument. If no `DataConnect` argument is passed in, then the generated SDK will call `getDataConnect(connectorConfig)` behind the scenes for you.

Below are examples of how to use the `example` connector's generated functions to execute each query. You can also follow the examples from the [Data Connect documentation](https://firebase.google.com/docs/data-connect/web-sdk#using-queries).

## GetCropInstancesForField
You can execute the `GetCropInstancesForField` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-generated/index.d.ts](./index.d.ts):
```typescript
getCropInstancesForField(vars: GetCropInstancesForFieldVariables): QueryPromise<GetCropInstancesForFieldData, GetCropInstancesForFieldVariables>;

interface GetCropInstancesForFieldRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: GetCropInstancesForFieldVariables): QueryRef<GetCropInstancesForFieldData, GetCropInstancesForFieldVariables>;
}
export const getCropInstancesForFieldRef: GetCropInstancesForFieldRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
getCropInstancesForField(dc: DataConnect, vars: GetCropInstancesForFieldVariables): QueryPromise<GetCropInstancesForFieldData, GetCropInstancesForFieldVariables>;

interface GetCropInstancesForFieldRef {
  ...
  (dc: DataConnect, vars: GetCropInstancesForFieldVariables): QueryRef<GetCropInstancesForFieldData, GetCropInstancesForFieldVariables>;
}
export const getCropInstancesForFieldRef: GetCropInstancesForFieldRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the getCropInstancesForFieldRef:
```typescript
const name = getCropInstancesForFieldRef.operationName;
console.log(name);
```

### Variables
The `GetCropInstancesForField` query requires an argument of type `GetCropInstancesForFieldVariables`, which is defined in [dataconnect-generated/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface GetCropInstancesForFieldVariables {
  fieldId: UUIDString;
}
```
### Return Type
Recall that executing the `GetCropInstancesForField` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `GetCropInstancesForFieldData`, which is defined in [dataconnect-generated/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface GetCropInstancesForFieldData {
  cropInstances: ({
    id: UUIDString;
    cropType: {
      name: string;
    };
      plantingDate: DateString;
      expectedHarvestDate: DateString;
      actualHarvestDate?: DateString | null;
      yieldQuantity?: number | null;
      yieldUnit?: string | null;
  } & CropInstance_Key)[];
}
```
### Using `GetCropInstancesForField`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, getCropInstancesForField, GetCropInstancesForFieldVariables } from '@dataconnect/generated';

// The `GetCropInstancesForField` query requires an argument of type `GetCropInstancesForFieldVariables`:
const getCropInstancesForFieldVars: GetCropInstancesForFieldVariables = {
  fieldId: ..., 
};

// Call the `getCropInstancesForField()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await getCropInstancesForField(getCropInstancesForFieldVars);
// Variables can be defined inline as well.
const { data } = await getCropInstancesForField({ fieldId: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await getCropInstancesForField(dataConnect, getCropInstancesForFieldVars);

console.log(data.cropInstances);

// Or, you can use the `Promise` API.
getCropInstancesForField(getCropInstancesForFieldVars).then((response) => {
  const data = response.data;
  console.log(data.cropInstances);
});
```

### Using `GetCropInstancesForField`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, getCropInstancesForFieldRef, GetCropInstancesForFieldVariables } from '@dataconnect/generated';

// The `GetCropInstancesForField` query requires an argument of type `GetCropInstancesForFieldVariables`:
const getCropInstancesForFieldVars: GetCropInstancesForFieldVariables = {
  fieldId: ..., 
};

// Call the `getCropInstancesForFieldRef()` function to get a reference to the query.
const ref = getCropInstancesForFieldRef(getCropInstancesForFieldVars);
// Variables can be defined inline as well.
const ref = getCropInstancesForFieldRef({ fieldId: ..., });

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = getCropInstancesForFieldRef(dataConnect, getCropInstancesForFieldVars);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.cropInstances);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.cropInstances);
});
```

## ListFields
You can execute the `ListFields` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-generated/index.d.ts](./index.d.ts):
```typescript
listFields(): QueryPromise<ListFieldsData, undefined>;

interface ListFieldsRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (): QueryRef<ListFieldsData, undefined>;
}
export const listFieldsRef: ListFieldsRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
listFields(dc: DataConnect): QueryPromise<ListFieldsData, undefined>;

interface ListFieldsRef {
  ...
  (dc: DataConnect): QueryRef<ListFieldsData, undefined>;
}
export const listFieldsRef: ListFieldsRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the listFieldsRef:
```typescript
const name = listFieldsRef.operationName;
console.log(name);
```

### Variables
The `ListFields` query has no variables.
### Return Type
Recall that executing the `ListFields` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `ListFieldsData`, which is defined in [dataconnect-generated/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface ListFieldsData {
  fields: ({
    id: UUIDString;
    name: string;
    locationDescription: string;
    sizeAcres: number;
    soilType?: string | null;
  } & Field_Key)[];
}
```
### Using `ListFields`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, listFields } from '@dataconnect/generated';


// Call the `listFields()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await listFields();

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await listFields(dataConnect);

console.log(data.fields);

// Or, you can use the `Promise` API.
listFields().then((response) => {
  const data = response.data;
  console.log(data.fields);
});
```

### Using `ListFields`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, listFieldsRef } from '@dataconnect/generated';


// Call the `listFieldsRef()` function to get a reference to the query.
const ref = listFieldsRef();

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = listFieldsRef(dataConnect);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.fields);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.fields);
});
```

# Mutations

There are two ways to execute a Data Connect Mutation using the generated Web SDK:
- Using a Mutation Reference function, which returns a `MutationRef`
  - The `MutationRef` can be used as an argument to `executeMutation()`, which will execute the Mutation and return a `MutationPromise`
- Using an action shortcut function, which returns a `MutationPromise`
  - Calling the action shortcut function will execute the Mutation and return a `MutationPromise`

The following is true for both the action shortcut function and the `MutationRef` function:
- The `MutationPromise` returned will resolve to the result of the Mutation once it has finished executing
- If the Mutation accepts arguments, both the action shortcut function and the `MutationRef` function accept a single argument: an object that contains all the required variables (and the optional variables) for the Mutation
- Both functions can be called with or without passing in a `DataConnect` instance as an argument. If no `DataConnect` argument is passed in, then the generated SDK will call `getDataConnect(connectorConfig)` behind the scenes for you.

Below are examples of how to use the `example` connector's generated functions to execute each mutation. You can also follow the examples from the [Data Connect documentation](https://firebase.google.com/docs/data-connect/web-sdk#using-mutations).

## AddNewEquipment
You can execute the `AddNewEquipment` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-generated/index.d.ts](./index.d.ts):
```typescript
addNewEquipment(vars: AddNewEquipmentVariables): MutationPromise<AddNewEquipmentData, AddNewEquipmentVariables>;

interface AddNewEquipmentRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: AddNewEquipmentVariables): MutationRef<AddNewEquipmentData, AddNewEquipmentVariables>;
}
export const addNewEquipmentRef: AddNewEquipmentRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
addNewEquipment(dc: DataConnect, vars: AddNewEquipmentVariables): MutationPromise<AddNewEquipmentData, AddNewEquipmentVariables>;

interface AddNewEquipmentRef {
  ...
  (dc: DataConnect, vars: AddNewEquipmentVariables): MutationRef<AddNewEquipmentData, AddNewEquipmentVariables>;
}
export const addNewEquipmentRef: AddNewEquipmentRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the addNewEquipmentRef:
```typescript
const name = addNewEquipmentRef.operationName;
console.log(name);
```

### Variables
The `AddNewEquipment` mutation requires an argument of type `AddNewEquipmentVariables`, which is defined in [dataconnect-generated/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface AddNewEquipmentVariables {
  userId: UUIDString;
  name: string;
  purchaseDate: DateString;
  type: string;
}
```
### Return Type
Recall that executing the `AddNewEquipment` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `AddNewEquipmentData`, which is defined in [dataconnect-generated/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface AddNewEquipmentData {
  equipment_insert: Equipment_Key;
}
```
### Using `AddNewEquipment`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, addNewEquipment, AddNewEquipmentVariables } from '@dataconnect/generated';

// The `AddNewEquipment` mutation requires an argument of type `AddNewEquipmentVariables`:
const addNewEquipmentVars: AddNewEquipmentVariables = {
  userId: ..., 
  name: ..., 
  purchaseDate: ..., 
  type: ..., 
};

// Call the `addNewEquipment()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await addNewEquipment(addNewEquipmentVars);
// Variables can be defined inline as well.
const { data } = await addNewEquipment({ userId: ..., name: ..., purchaseDate: ..., type: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await addNewEquipment(dataConnect, addNewEquipmentVars);

console.log(data.equipment_insert);

// Or, you can use the `Promise` API.
addNewEquipment(addNewEquipmentVars).then((response) => {
  const data = response.data;
  console.log(data.equipment_insert);
});
```

### Using `AddNewEquipment`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, addNewEquipmentRef, AddNewEquipmentVariables } from '@dataconnect/generated';

// The `AddNewEquipment` mutation requires an argument of type `AddNewEquipmentVariables`:
const addNewEquipmentVars: AddNewEquipmentVariables = {
  userId: ..., 
  name: ..., 
  purchaseDate: ..., 
  type: ..., 
};

// Call the `addNewEquipmentRef()` function to get a reference to the mutation.
const ref = addNewEquipmentRef(addNewEquipmentVars);
// Variables can be defined inline as well.
const ref = addNewEquipmentRef({ userId: ..., name: ..., purchaseDate: ..., type: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = addNewEquipmentRef(dataConnect, addNewEquipmentVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.equipment_insert);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.equipment_insert);
});
```

## UpdateTaskStatus
You can execute the `UpdateTaskStatus` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-generated/index.d.ts](./index.d.ts):
```typescript
updateTaskStatus(vars: UpdateTaskStatusVariables): MutationPromise<UpdateTaskStatusData, UpdateTaskStatusVariables>;

interface UpdateTaskStatusRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: UpdateTaskStatusVariables): MutationRef<UpdateTaskStatusData, UpdateTaskStatusVariables>;
}
export const updateTaskStatusRef: UpdateTaskStatusRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
updateTaskStatus(dc: DataConnect, vars: UpdateTaskStatusVariables): MutationPromise<UpdateTaskStatusData, UpdateTaskStatusVariables>;

interface UpdateTaskStatusRef {
  ...
  (dc: DataConnect, vars: UpdateTaskStatusVariables): MutationRef<UpdateTaskStatusData, UpdateTaskStatusVariables>;
}
export const updateTaskStatusRef: UpdateTaskStatusRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the updateTaskStatusRef:
```typescript
const name = updateTaskStatusRef.operationName;
console.log(name);
```

### Variables
The `UpdateTaskStatus` mutation requires an argument of type `UpdateTaskStatusVariables`, which is defined in [dataconnect-generated/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface UpdateTaskStatusVariables {
  id: UUIDString;
  status: string;
}
```
### Return Type
Recall that executing the `UpdateTaskStatus` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `UpdateTaskStatusData`, which is defined in [dataconnect-generated/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface UpdateTaskStatusData {
  task_update?: Task_Key | null;
}
```
### Using `UpdateTaskStatus`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, updateTaskStatus, UpdateTaskStatusVariables } from '@dataconnect/generated';

// The `UpdateTaskStatus` mutation requires an argument of type `UpdateTaskStatusVariables`:
const updateTaskStatusVars: UpdateTaskStatusVariables = {
  id: ..., 
  status: ..., 
};

// Call the `updateTaskStatus()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await updateTaskStatus(updateTaskStatusVars);
// Variables can be defined inline as well.
const { data } = await updateTaskStatus({ id: ..., status: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await updateTaskStatus(dataConnect, updateTaskStatusVars);

console.log(data.task_update);

// Or, you can use the `Promise` API.
updateTaskStatus(updateTaskStatusVars).then((response) => {
  const data = response.data;
  console.log(data.task_update);
});
```

### Using `UpdateTaskStatus`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, updateTaskStatusRef, UpdateTaskStatusVariables } from '@dataconnect/generated';

// The `UpdateTaskStatus` mutation requires an argument of type `UpdateTaskStatusVariables`:
const updateTaskStatusVars: UpdateTaskStatusVariables = {
  id: ..., 
  status: ..., 
};

// Call the `updateTaskStatusRef()` function to get a reference to the mutation.
const ref = updateTaskStatusRef(updateTaskStatusVars);
// Variables can be defined inline as well.
const ref = updateTaskStatusRef({ id: ..., status: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = updateTaskStatusRef(dataConnect, updateTaskStatusVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.task_update);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.task_update);
});
```

