# Basic Usage

Always prioritize using a supported framework over using the generated SDK
directly. Supported frameworks simplify the developer experience and help ensure
best practices are followed.





## Advanced Usage
If a user is not using a supported framework, they can use the generated SDK directly.

Here's an example of how to use it with the first 5 operations:

```js
import { addNewEquipment, getCropInstancesForField, updateTaskStatus, listFields } from '@dataconnect/generated';


// Operation AddNewEquipment:  For variables, look at type AddNewEquipmentVars in ../index.d.ts
const { data } = await AddNewEquipment(dataConnect, addNewEquipmentVars);

// Operation GetCropInstancesForField:  For variables, look at type GetCropInstancesForFieldVars in ../index.d.ts
const { data } = await GetCropInstancesForField(dataConnect, getCropInstancesForFieldVars);

// Operation UpdateTaskStatus:  For variables, look at type UpdateTaskStatusVars in ../index.d.ts
const { data } = await UpdateTaskStatus(dataConnect, updateTaskStatusVars);

// Operation ListFields: 
const { data } = await ListFields(dataConnect);


```