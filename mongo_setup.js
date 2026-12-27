// ============================================================
//  ReviewLense - MongoDB Setup (ENHANCED)
//  Run this in MongoDB Shell: mongosh
// ============================================================

use reviewlense_db

// Drop old collection if it exists
db.reviews.drop()

// Insert rich sample reviews
db.reviews.insertMany([
    {
        product_id: 1,
        product_name: "Samsung Galaxy S24",
        user_id: 1,
        username: "ali_khan",
        rating: 5,
        comment: "Absolutely amazing phone! Camera quality is top notch and the battery lasts all day.",
        sentiment: "positive",
        date: new Date("2024-12-01")
    },
    {
        product_id: 1,
        product_name: "Samsung Galaxy S24",
        user_id: 2,
        username: "zara_ali",
        rating: 4,
        comment: "Great phone but the price is a bit high. Still, best Android out there.",
        sentiment: "positive",
        date: new Date("2024-12-05")
    },
    {
        product_id: 1,
        product_name: "Samsung Galaxy S24",
        user_id: 3,
        username: "bilal_ch",
        rating: 2,
        comment: "Overheats a lot. Very disappointed with the performance under load.",
        sentiment: "negative",
        date: new Date("2024-12-10")
    },
    {
        product_id: 2,
        product_name: "Nike Air Max 2024",
        user_id: 4,
        username: "nadia_r",
        rating: 5,
        comment: "Super comfortable! Best shoes I have ever worn. Love them.",
        sentiment: "positive",
        date: new Date("2024-11-20")
    },
    {
        product_id: 2,
        product_name: "Nike Air Max 2024",
        user_id: 1,
        username: "ali_khan",
        rating: 3,
        comment: "Average quality for the price. Expected better from Nike.",
        sentiment: "neutral",
        date: new Date("2024-11-25")
    },
    {
        product_id: 3,
        product_name: "Nescafe Gold Coffee",
        user_id: 2,
        username: "zara_ali",
        rating: 5,
        comment: "Best coffee ever! Love the rich taste every single morning.",
        sentiment: "positive",
        date: new Date("2024-10-15")
    },
    {
        product_id: 4,
        product_name: "Sony WH-1000XM5 Headphones",
        user_id: 3,
        username: "bilal_ch",
        rating: 5,
        comment: "Noise cancellation is outstanding. Worth every rupee! Excellent sound.",
        sentiment: "positive",
        date: new Date("2024-11-01")
    },
    {
        product_id: 4,
        product_name: "Sony WH-1000XM5 Headphones",
        user_id: 4,
        username: "nadia_r",
        rating: 1,
        comment: "Terrible build quality. The headband broke after 2 weeks. Awful product.",
        sentiment: "negative",
        date: new Date("2024-11-15")
    },
    {
        product_id: 5,
        product_name: "Haier 1.5 Ton AC",
        user_id: 1,
        username: "ali_khan",
        rating: 4,
        comment: "Cools very fast. Electricity consumption is reasonable. Happy with it.",
        sentiment: "positive",
        date: new Date("2024-09-01")
    },
    {
        product_id: 6,
        product_name: "Xiaomi Redmi Note 13",
        user_id: 2,
        username: "zara_ali",
        rating: 4,
        comment: "Great value for money. Camera is decent. Battery life is fantastic.",
        sentiment: "positive",
        date: new Date("2024-12-08")
    },
    {
        product_id: 6,
        product_name: "Xiaomi Redmi Note 13",
        user_id: 4,
        username: "nadia_r",
        rating: 2,
        comment: "MIUI is terrible. Too many bloatware apps. Not worth it.",
        sentiment: "negative",
        date: new Date("2024-12-12")
    },
    {
        product_id: 7,
        product_name: "Adidas Ultraboost 22",
        user_id: 3,
        username: "bilal_ch",
        rating: 5,
        comment: "Amazing shoes! Perfect for running. Very comfortable and stylish.",
        sentiment: "positive",
        date: new Date("2024-10-20")
    }
])

print("ReviewLense MongoDB Setup Complete!")
print("Total reviews inserted: " + db.reviews.countDocuments())
db.reviews.find().pretty()
